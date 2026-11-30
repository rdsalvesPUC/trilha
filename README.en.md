[🇧🇷 Português](README.md) | 🇺🇸 English

# Trilha (trail)

> Evaluate the trajectory — how the person formulated, corrected and refined — not just the result.

## What it is for

Today almost nobody writes code by hand: we delegate to AI. The work has moved — from implementing to steering. But AI sessions pile up hundreds of prompts with no way to search, audit or share that path.

**Trilha** records a project's prompt trajectory, prompt by prompt, in order to:

- **audit** your own trajectory;
- **answer** "how did you do that, which prompts did you use?";
- **share** the experience so others can replicate, analyze or learn from it;
- in the future, let **teachers assess students** by their trajectory, not only by the result.

## How it works (planned)

1. **Capture:** each prompt is recorded with context (time, session, project, what the AI did next), using Claude Code hooks.
2. **Reading:** search, timeline, marking of turning points, and export as a trail someone else can follow.

Build order: first for personal use (the author as benchmark), then as an assessment tool for teachers.

## Status

Early stage: repository setup done; capture not implemented yet. See [docs/decisoes.md](docs/decisoes.md) (Portuguese).

## How to use

Nothing to install yet. Instructions will land here once capture exists.

## Documentation (Portuguese)

- [docs/handoff-inicial.md](docs/handoff-inicial.md) — where the idea came from.
- [docs/decisoes.md](docs/decisoes.md) — decisions, process and next steps.
- [CLAUDE.md](CLAUDE.md) — working rules for Claude sessions in this repository.

## License

[MIT](LICENSE)
