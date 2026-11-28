#!/usr/bin/env python3
"""Regenerate the kernel patch status block in README.md.

Sources:
  * torvalds/linux (GitHub search by author name)  -> applied to mainline
  * Patchwork API (submitter id)                    -> applied to a subsystem tree / pending
Only the text between the PATCHES markers in README.md is rewritten.
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

AUTHOR_NAME = os.environ.get("KERNEL_AUTHOR_NAME", "Christian Melendez")
SUBMITTER_ID = int(os.environ.get("PATCHWORK_SUBMITTER_ID", "223893"))
README = os.environ.get("README_PATH", "README.md")
START = "<!-- PATCHES:START -->"
END = "<!-- PATCHES:END -->"
UA = "byteshiftlabs-profile-updater"


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def normalize(subject):
    # Strip leading [PATCH ...] / [1/2] tags, then collapse case and spacing.
    s = subject.strip()
    while s.startswith("["):
        end = s.find("]")
        if end == -1:
            break
        s = s[end + 1:].lstrip()
    return re.sub(r"\s+", " ", s).lower()


def mainline_commits():
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    q = urllib.parse.quote(f'repo:torvalds/linux author-name:"{AUTHOR_NAME}"')
    data = get_json(f"https://api.github.com/search/commits?q={q}&per_page=100&sort=author-date", headers)
    out = []
    for item in data.get("items", []):
        c = item["commit"]
        out.append({
            "subject": c["message"].split("\n", 1)[0],
            "sha": item["sha"],
            "date": c["author"]["date"][:10],
            "url": item["html_url"],
        })
    return out


def patchwork_patches():
    patches = []
    page = 1
    while True:
        url = (f"https://patchwork.kernel.org/api/1.2/patches/"
               f"?submitter={SUBMITTER_ID}&per_page=100&page={page}")
        batch = get_json(url)
        if not batch:
            break
        patches.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return patches


APPLIED_RE = re.compile(r"was applied to ([\w./-]+)|applied to ([\w./-]+\.git)", re.IGNORECASE)


def apply_notice(patch_id):
    """Return (tree, date) if Patchwork recorded a subsystem-tree apply notice."""
    comments = get_json(f"https://patchwork.kernel.org/api/1.2/patches/{patch_id}/comments/")
    for c in comments:
        body = c.get("content", "")
        if not body.startswith("Hello:") or "applied to" not in body:
            continue
        m = APPLIED_RE.search(body)
        if m:
            tree = m.group(1) or m.group(2)
            return tree, c["date"][:10]
    return None


def build_block(mainline, subsystem, pending):
    # No timestamp here: a daily-changing line would make the workflow commit every day.
    lines = ["_Generated automatically from torvalds/linux and Patchwork._", ""]

    lines.append("**Applied to mainline (`main`)**")
    lines.append("")
    if mainline:
        for m in mainline:
            lines.append(f"- [{m['subject']}]({m['url']}) — {m['date']}")
    else:
        lines.append("- None yet.")
    lines.append("")

    lines.append("**Applied to a subsystem tree, not yet in mainline**")
    lines.append("")
    if subsystem:
        for s in subsystem:
            lines.append(f"- [{s['subject']}]({s['url']}) — `{s['tree']}`, {s['date']}")
    else:
        lines.append("- None.")
    lines.append("")

    lines.append("**Pending review**")
    lines.append("")
    if pending:
        for p in pending:
            lines.append(f"- [{p['subject']}]({p['url']}) — {p['state']}")
    else:
        lines.append("- None.")
    return "\n".join(lines)


def main():
    mainline = mainline_commits()
    main_subjects = {normalize(m["subject"]) for m in mainline}

    subsystem, pending = [], []
    seen = set()
    for p in patchwork_patches():
        subj = p["name"]
        key = normalize(subj)
        if key in main_subjects or key in seen:
            continue  # already in mainline, or same patch posted to another project
        seen.add(key)
        notice = apply_notice(p["id"])
        if notice:
            tree, date = notice
            subsystem.append({"subject": subj, "url": p["web_url"], "tree": tree, "date": date})
        elif p["state"] not in ("rejected", "superseded", "not-applicable"):
            pending.append({"subject": subj, "url": p["web_url"], "state": p["state"]})

    block = build_block(mainline, subsystem, pending)

    with open(README, encoding="utf-8") as f:
        text = f.read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(text):
        sys.exit(f"markers {START} / {END} not found in {README}")
    new = pattern.sub(lambda _: f"{START}\n{block}\n{END}", text, count=1)
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    print(f"mainline={len(mainline)} subsystem={len(subsystem)} pending={len(pending)}")


if __name__ == "__main__":
    main()
