<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/a/a6/Evening_light_over_Barcelona.jpg" width="100%" alt="Aerial view of Barcelona at golden hour, showing the Eixample grid, the harbor, and the Collserola hills. Photo by Mike McBey, CC BY 2.0." />
</p>

<h1 align="center">byteshiftlabs</h1>
<p align="center">
  Low-level systems, processor architectures, and the fundamentals beneath the abstractions.
</p>

<p align="center">
  <a href="https://byteshiftlabs.com">
    <img src="https://img.shields.io/badge/byteshiftlabs.com-000000?style=for-the-badge&logo=firefox&logoColor=white" />
  </a>
  <a href="https://www.linkedin.com/in/christian-mel%C3%A9ndez-n%C3%BA%C3%B1ez-319a79202/">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
</p>

<p align="center"><b>No follow-for-follow.</b></p>

---

## About me

I'm an embedded software engineer with a strong interest in embedded systems, processor architectures, and OS fundamentals. I studied Informatics Engineering at FIB‑UPC (Polytechnic University of Catalonia), where I majored in Computer Engineering. What draws me to this kind of work is wanting to understand systems at a deeper level — what's really happening beneath the abstractions.

Beyond embedded development, I'm also interested in AI/ML, HPC, and the intersection of computer science and neuroscience.

I'm currently looking for open-source projects to contribute to. When contributing to someone else's project, I follow and adapt to that project's own AI usage policy, whatever it is.

---

## Upstream Contributions

Work reviewed and accepted into other people's projects.

<!-- PATCHES:START -->
_Generated automatically from torvalds/linux and Patchwork. Last update: 2026-11-28._

**Applied to mainline (`main`)**

- [perf stat: Document task-clock/cpu-clock in TIMINGS](https://github.com/torvalds/linux/commit/d6f751c7adadf305d90001e86943af65ac75ef8f) — 2026-09-23
- [MAINTAINERS: add missing entry for b53.rst](https://github.com/torvalds/linux/commit/6b2462f07cb74cd0a5cb868b36c09e9f51f56d3f) — 2026-09-22
- [Documentation: netvsc: Remove stale "not yet supported" XDP_REDIRECT note](https://github.com/torvalds/linux/commit/9eab111e765729e93087ff86a2ec9b2ae42d0fa5) — 2026-09-02

**Applied to a subsystem tree, not yet in mainline**

- [[1/2] Documentation: dsa: b53: fix stale tagging-support section](https://patchwork.kernel.org/project/netdevbpf/patch/20260922211439.369917-1-chrismelnu@gmail.com/) — `netdev/net.git`, 2026-09-29

**Pending review**

- [PCI: vgaarb: Remove stale "not implemented" notes from docs](https://patchwork.kernel.org/project/linux-pci/patch/20260807200639.172487-1-chrismelnu@gmail.com/) — new
<!-- PATCHES:END -->

---

## Featured

Projects I build for fun with AI — not only to learn the foundations behind them in depth, but to test the limits of my AI tools. My contributions to other people's open-source projects are below, under Upstream Contributions / In Progress / Blocked.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 75%" />
</colgroup>
<thead>
<tr><th>Project</th><th>Description</th></tr>
</thead>
<tbody>
<tr><td><a href="https://github.com/byteshiftlabs/thunderos">⚡&nbsp;thunderos</a></td><td>Lightweight RISC-V operating system — a clean foundation for OS development and embedded systems experimentation.</td></tr>
<tr><td><a href="https://github.com/byteshiftlabs/gates">⚙️&nbsp;gates</a></td><td>C-to-VHDL compiler. Parses a useful subset of C and emits synthesizable VHDL for hardware generation.</td></tr>
<tr><td><a href="https://github.com/byteshiftlabs/llmdb">🔭&nbsp;llmdb</a></td><td>GDB/MI MCP server that exposes interactive debugging as tools an LLM can call — set breakpoints, step through code, inspect variables, and read backtraces.</td></tr>
<tr><td><a href="https://github.com/byteshiftlabs/gbglow">🎮&nbsp;gbglow</a></td><td>A GameBoy emulator.</td></tr>
<tr><td><a href="https://github.com/byteshiftlabs/rubric">🧭&nbsp;rubric</a></td><td>A set of reusable prompt guides for AI-assisted software work — shared rules, task workflows, and per-model adapters (Claude, GPT, Gemini, Llama, Mistral, Grok). Can also run as an MCP server.</td></tr>
</tbody>
</table>

More byteshiftlabs work is in development and not yet published.

---

## In Progress

Work on other people's repos that I'm actively working on right now.

- [zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr) *(fork [PR #1](https://github.com/byteshiftlabs/zephyr/pull/1))* — BCM2837 legacy interrupt controller driver for the Raspberry Pi 3B, SMP support still stubbed. Work in progress on my own fork; not yet decided whether to submit upstream.

## Blocked

Work on other people's repos that is paused — either waiting on a maintainer, or because I'm not sure yet whether it's worth pursuing further.

- [PCSX2/pcsx2](https://github.com/PCSX2/pcsx2) — my intention was to add full TLB support, something users have asked for in PCSX2's own issues (*[#11910](https://github.com/PCSX2/pcsx2/issues/11910)*); I'd been designing and building my own ASID-contention tracker locally toward that. Not pushed anywhere yet.
- [kannagi0303/yt-dlp-gui-v2](https://github.com/kannagi0303/yt-dlp-gui-v2) — Ubuntu platform support, done on a local branch. Undecided whether it's worth opening as a PR upstream.
- [bsc-loca/mmu](https://github.com/bsc-loca/mmu) *([issue #3](https://github.com/bsc-loca/mmu/issues/3))* — reported a hardcoded/undriven signal in the TLB module; no maintainer reply since opening it.

---

## Other Projects

<details>
<summary><b>Show more</b></summary>

#### [🧠 ml_covert_awareness_detector](https://github.com/byteshiftlabs/ml_covert_awareness_detector)
> ML system for detecting covert consciousness from fMRI data during anesthesia.

</details>

---

## Languages

<p align="center">
  <img src="https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white"/>
  <img src="https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white"/>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Assembly-525252?style=for-the-badge&logo=assemblyscript&logoColor=white"/>
  <img src="https://img.shields.io/badge/Bash-121011?style=for-the-badge&logo=gnu-bash&logoColor=white"/>
  <img src="https://img.shields.io/badge/LaTeX-47A141?style=for-the-badge&logo=latex&logoColor=white"/>
  <img src="https://img.shields.io/badge/VHDL-6E3B9E?style=for-the-badge&logo=kicad&logoColor=white"/>
</p>

## Tools & Platforms

<p align="center">
  <img src="https://img.shields.io/badge/CMake-064F8C?style=for-the-badge&logo=cmake&logoColor=white"/>
  <img src="https://img.shields.io/badge/Conan-6699CB?style=for-the-badge&logo=conan&logoColor=white"/>
  <img src="https://img.shields.io/badge/Sphinx-000000?style=for-the-badge&logo=sphinx&logoColor=white"/>
  <img src="https://img.shields.io/badge/GDB-000000?style=for-the-badge&logo=gnu&logoColor=white"/>
  <img src="https://img.shields.io/badge/Wireshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white"/>
  <img src="https://img.shields.io/badge/QNX-000000?style=for-the-badge&logo=blackberry&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-2CA5E0?style=for-the-badge&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white"/>
  <img src="https://img.shields.io/badge/Artifactory-40BE46?style=for-the-badge&logo=jfrog&logoColor=white"/>
  <img src="https://img.shields.io/badge/Git-E44C30?style=for-the-badge&logo=git&logoColor=white"/>
  <img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black"/>
  <img src="https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white"/>
  <img src="https://img.shields.io/badge/GitHub_Copilot-000000?style=for-the-badge&logo=githubcopilot&logoColor=white"/>
  <img src="https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white"/>
</p>


## Workflow & Process

<p align="center">
  <img src="https://img.shields.io/badge/Jira-0052CC?style=for-the-badge&logo=jira&logoColor=white"/>
  <img src="https://img.shields.io/badge/Confluence-172B4D?style=for-the-badge&logo=confluence&logoColor=white"/>
  <img src="https://img.shields.io/badge/Bitbucket-0047B3?style=for-the-badge&logo=bitbucket&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scaled_Agile-009CDE?style=for-the-badge&logo=agile&logoColor=white"/>
  <img src="https://img.shields.io/badge/Agile-22A7E0?style=for-the-badge&logo=scrumalliance&logoColor=white"/>
</p>

## Starting With

<p align="center">
  <img src="https://img.shields.io/badge/QEMU-FF6600?style=for-the-badge&logo=qemu&logoColor=white"/>
  <img src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white"/>
  <img src="https://img.shields.io/badge/RISC--V-283272?style=for-the-badge&logo=riscv&logoColor=white"/>
  <img src="https://img.shields.io/badge/MCP_Servers-181818?style=for-the-badge&logo=anthropic&logoColor=white"/>
  <img src="https://img.shields.io/badge/AI%2FML-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
</p>
