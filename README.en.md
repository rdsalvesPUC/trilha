<div align="center">

[🇧🇷 Português](README.md) | 🇺🇸 English

# 👣 Trilha (trail)

**The `git log` of your reasoning with AI.**
Records, prompt by prompt, how you formulated, corrected and refined a project built with AI, so the trajectory can be audited, shared and assessed, not just the result.

![version](https://img.shields.io/badge/version-unreleased-c02c24)
![status](https://img.shields.io/badge/status-in%20development-f2c08c)
![platforms](https://img.shields.io/badge/platforms-Claude%20·%20Codex%20·%20Gemini%20·%20Cursor%20·%20Antigravity-3c6f6c)
![license](https://img.shields.io/badge/license-MIT-141a24)

[The problem](#the-problem) · [What trilha does](#what-trilha-does) · [How it will work](#how-it-will-work) · [Cross-platform](#cross-platform) · [Status](#status-and-next-steps) · [Repository](#whats-in-this-repository) · [Credit](#open-use-and-credit) · [Versions](CHANGELOG.md)

</div>

---

## The problem

Almost nobody writes code by hand anymore: we delegate to AI. The work didn't end, it moved. Thinking and implementing used to share the time; today most of it is **strategy to steer the AI** toward the result.

But that strategy vanishes. A long session piles up hundreds of prompts, and there is no way to:

| | |
|---|---|
| 🔎 **Search** | Finding "the last time I asked it to generate the graph" means scrolling message by message. |
| 🧾 **Audit** | Review your own trajectory: where you went off course, where you corrected, what worked. |
| 💬 **Answer** | "How did you do that? Which prompts did you use?" |
| 🤝 **Share** | Hand the path to someone else to replicate, analyze or learn from. |
| 🎓 **Assess** | In college, AI-written code has lost value as evidence. What reveals the student is **how they steered the AI**. |

> **North star.** Evaluate the trajectory (how the person formulated, corrected and refined), not just the result.

Where the idea came from: [docs/handoff-inicial.md](docs/handoff-inicial.md) (Portuguese).

---

## What trilha does

Two layers, built in this order: first for personal use (the author as benchmark), then as a tool for teachers to assess students.

| Layer | What it does |
|---|---|
| **Capture** | Records every prompt automatically, with context: time, session, project and what the AI did next. No dependency on the AI vendors. |
| **Reading** | Search, timeline, marking of **turning points** (where the course was corrected) and export as a trail someone else can follow. |

---

## How it will work

> Planned design. Only the recording core is implemented; each platform's details will be confirmed before building.

```mermaid
flowchart LR
    U(["🧑‍💻 You"]) -- prompt --> IA["🤖 AI tool<br/>Claude Code, Codex, Gemini…"]
    IA -- trigger on every prompt --> AD["🔌 Platform adapter<br/>hook, extension"]
    AD --> CORE["👣 Trilha core<br/>records the entry"]
    CORE --> LOG[("📜 Trajectory log")]
    LOG --> LER["🔎 Reading<br/>search · timeline · turning points"]
    LER --> EXP["📤 Exported trail"]
    EXP --> P(["👥 Readers<br/>you, peers, teacher"])
```

### Threads that open and settle

Inspired by T3 Code's thread inbox: each problem is a thread that opens and, once solved, **settles**. The settle moment is the natural trigger to consolidate that thread's trajectory.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Open: new problem
    Open --> Settled: solved → consolidate trajectory
    Settled --> Open: reopened → record the return
    Settled --> [*]
```

Reopening a thread is data too: returning to a problem that seemed solved signals a course correction. The project's trajectory becomes the sum of **solved problem units**, and a teacher assesses each one instead of a weeks-long conversation.

---

## Cross-platform

Trilha is not just for Claude Code. It will ship as a skill/plugin installable in any common commercial AI tool.

```mermaid
flowchart TB
    CORE["👣 Trilha core<br/>platform-independent"]
    SK["📘 SKILL.md<br/>Agent Skills open standard"]
    CORE --- SK
    SK --> CC["Claude Code"] & CX["Codex"] & GM["Gemini"] & CU["Cursor"] & AG["Antigravity"]
```

| Piece | What it is |
|---|---|
| **Core** | Records and reads the trail. Depends on no platform. |
| **Skill** | A `SKILL.md` following the Agent Skills open standard, read by the major tools. |
| **Per-platform adapter** | Each tool's manifest and capture trigger (hooks, extensions). The only part that changes between platforms. |
| **Distribution** | A single GitHub repository; each version is a `vX.Y.Z` tag with a [CHANGELOG](CHANGELOG.md) entry. |

The survey of how each platform installs and distributes is in [docs/distribuicao.md](docs/distribuicao.md) (Portuguese).

---

## Status and next steps

**In development.** The core (record, redact sensitive data and chain hashes) is ready; it is not yet wired to the AI tools, so **there is nothing to install yet**. Install instructions will land here with the first version (`0.1.0`).

Next steps (full list in [docs/decisoes.md](docs/decisoes.md#em-aberto), Portuguese):

- [x] Architecture: record, sensitive data, capture, report and packaging ([docs/arquitetura.md](docs/arquitetura.md), Portuguese).
- [x] Confirm distribution on Claude Code and Codex against official docs.
- [x] Capture prototype on Claude Code and Codex.
- [x] Core: record, redaction and hash chain ([src/trilha/](src/trilha/)).
- [ ] Adapters, reports and commands, up to `0.1.0`.
- [ ] Open, settle and reopen thread cycle.

---

## What's in this repository

```
trilha/
├── docs/
│   ├── handoff-inicial.md   # Where the idea came from
│   ├── decisoes.md          # Decisions, process and open items
│   ├── escopo.md            # What trilha is, does and delivers
│   ├── distribuicao.md      # How to distribute on each platform
│   ├── arquitetura.md       # How trilha works inside
│   ├── anexo-payloads.md    # What the capture hook actually receives
│   └── referencias/         # Index of BSI (PUCPR) curriculum and syllabi
├── src/trilha/              # Python core (3.11+, standard library only)
├── tests/                   # Tests: python -m unittest
├── .github/CODEOWNERS       # Every change goes through maintainer review
├── CHANGELOG.md             # What changed in each version
├── CLAUDE.md                # Rules for developing with Claude
├── README.md                # Portuguese README
└── README.en.md             # This file
```

### Project rules

- Documentation in Portuguese; code, commits and branches in English.
- Nothing reaches `main` without a PR and maintainer review.
- Every relevant decision goes to [docs/decisoes.md](docs/decisoes.md), and every relevant change to the [CHANGELOG](CHANGELOG.md).

---

## Open use and credit

Trilha is an open project. You may use, copy, modify, adapt it for your institution, redistribute it and build it into other projects, including commercial ones.

The only ask is that you **give proper credit**: keep the license notice and cite the original project. For example:

> Based on [trilha](https://github.com/rdsalvesPUC/trilha), by Rodrigo Alves.

Released under the [MIT License](LICENSE), which requires keeping the copyright and license notice in copies and derivatives.

The credential detection rules come from [gitleaks](https://github.com/gitleaks/gitleaks), by Zachary Rice, also under the [MIT License](src/trilha/gitleaks.LICENSE).

---

<div align="center">

Made at PUCPR, with AI. Full history in the [CHANGELOG](CHANGELOG.md).

</div>
