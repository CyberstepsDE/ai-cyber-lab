# Gap Checker

A small GRC web app you build with Claude Code and put online: a colleague pastes a text,
picks a control, and gets a status, word-for-word quotes (checked by the app itself),
what is missing and follow-up questions. The model runs on your own Azure subscription.

Step by step, with every command and prompt: [docs/gap-checker.md](../../docs/gap-checker.md).

| File | What it is |
|---|---|
| `BRIEF.md` | The brief you give Claude Code |
| `CLAUDE.md` | Rules for the building agent |
| `controls.json` | The five controls with their requirement and references |
| `test-cases/` | Practice texts to paste |
| `.env.example` | The settings the app needs, without values |
| `reference/` | A finished version, to compare with when you are stuck |

Practice texts only: everything you paste is sent to the model provider.
