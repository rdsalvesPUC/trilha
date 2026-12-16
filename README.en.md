<div align="center">

[🇧🇷 Português](README.md) | 🇺🇸 English

# 👣 Trilha (trail)

**The `git log` of your reasoning with AI.**
Records, prompt by prompt, how you formulated, corrected and refined a project built with AI, so the trajectory can be audited, shared and assessed, not just the result.

![version](https://img.shields.io/badge/version-unreleased-c02c24)
![status](https://img.shields.io/badge/status-in%20development-f2c08c)
![platforms](https://img.shields.io/badge/platforms-Claude%20·%20Codex%20·%20Gemini%20·%20Cursor%20·%20Antigravity-3c6f6c)
![license](https://img.shields.io/badge/license-MIT-141a24)

[The problem](#the-problem) · [What trilha does](#what-trilha-does) · [How it will work](#how-it-will-work) · [Install](#install) · [Cross-platform](#cross-platform) · [Status](#status-and-next-steps) · [Repository](#whats-in-this-repository) · [Credit](#open-use-and-credit) · [Versions](CHANGELOG.md)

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

> Planned design. Recording, the report and search already work on Claude Code and Codex; turning points do not yet.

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

## Install

> Development version (`0.0.2`), ahead of the `0.1.0` release. Tested on Windows 11; not yet on Mac or Linux.

**First:** install [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) **3.11 or newer** and the [GitHub CLI](https://cli.github.com/) (`gh`), then sign in with `gh auth login`.

Trilha is installed once per machine and **enabled in each project**. A project without trilha enabled records nothing. The commands and their messages are in Portuguese.

### Claude Code (desktop app, Code tab)

1. **+** button next to the message box → **Plugins** → **Manage plugins**.
2. **Add** → **Add marketplace** → **Add from a repository** → type `rdsalvesPUC/trilha`.
3. Find **trilha** and click **Add to this computer**.

From the command line:

```
claude plugin marketplace add rdsalvesPUC/trilha
claude plugin install trilha@trilha
```

**Update:** update the `trilha` marketplace on the same plugins screen, or run `claude plugin marketplace update trilha` and `claude plugin update trilha@trilha`.

### Codex (desktop app)

1. **Plugins** screen → **Add** → **Add a marketplace**.
2. In **Source**, type `rdsalvesPUC/trilha` (leave the other fields empty) and click **Add marketplace**.
3. Install the **trilha** plugin.
4. **Approve the hook** in **Settings › Hooks**. Without this nothing is recorded.

From the command line:

```
codex plugin marketplace add rdsalvesPUC/trilha
codex plugin add trilha@trilha
```

**Update:** update the `trilha` marketplace on the Plugins screen, or run `codex plugin marketplace upgrade`; then **approve the hook again**.

> ⚠️ **On Codex, every trilha update requires approving the hook again.** Until you do, recording stays stopped **with no warning at all**. To check, ask to enable trilha: it shows the date and time of the last recorded prompt.

### Enable in a project

Inside the project (a Git repository), ask "liga o trilha neste projeto" ("turn trilha on in this project") or use the shortcut: `/trilha:ligar` on Claude Code, `$` → **ligar** on Codex.

- From then on, each prompt becomes a line in `trilha/<your-username>/`, with sensitive data already redacted.
- Every commit takes the `trilha/` folder with it. You see everything in the diff before handing in.
- To stop: "desliga o trilha" (`/trilha:desligar`). It applies only to you: your teammates keep recording, and what was already recorded stays in the project.
- A teammate who clones a project with trilha enabled, and has trilha installed, records too, in their own folder.

### Read the trail

Ask in plain language or use the shortcut (on Codex, `$` → the name):

| Shortcut | What for |
|---|---|
| `/trilha:relatorio` (report) | Opens the project report in the browser and shows your last recorded prompt. |
| `/trilha:buscar` (search) | Finds past prompts by word. |
| `/trilha:verificar` (verify) | Tells whether the record was altered. |
| `/trilha:ocultar` (redact) | Hides an excerpt the automatic redaction missed. The record shows that something was redacted, not what. What was already committed stays in the Git history. |

The project report is `trilha/relatorio.html`. Once the repository is downloaded, open it with a double click and choose the `trilha` folder. The page shows who took part, activity over time and each session down to the prompt text. The logs are read only by the browser and nothing is sent anywhere. It also lists the repository's collaborators on GitHub, including anyone who never sent a prompt. The numbers help you find where to read; they are not a grade. The report is in Portuguese.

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

**In development.** Recording (with sensitive data redaction and a hash chain) and reading (report, search, verification) already work on Claude Code and Codex ([install](#install)); real use is still missing before the release. The first released version will be `0.1.0`.

Next steps (full list in [docs/decisoes.md](docs/decisoes.md#em-aberto), Portuguese):

- [x] Architecture: record, sensitive data, capture, report and packaging ([docs/arquitetura.md](docs/arquitetura.md), Portuguese).
- [x] Confirm distribution on Claude Code and Codex against official docs.
- [x] Capture prototype on Claude Code and Codex.
- [x] Core: record, redaction and hash chain ([src/trilha/](src/trilha/)).
- [x] Adapters, plugin on both platforms, enable/disable and the Git pre-commit.
- [x] Reports and reading commands.
- [ ] Real use and the `0.1.0` release.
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
├── .claude-plugin/          # Claude Code plugin and marketplace
├── .codex-plugin/           # Codex plugin
├── .agents/plugins/         # Codex marketplace
├── hooks/hooks.json         # Capture trigger, the same on both platforms
├── skills/                  # Shortcuts: ligar, desligar, relatorio, buscar, verificar, ocultar
├── src/hook.py              # Adapter: what the hook runs
├── src/cli.py               # What the shortcuts run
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
