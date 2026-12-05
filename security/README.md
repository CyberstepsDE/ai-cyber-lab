# Security of AI systems: practice material

Material for the AI security sessions: a small agent with tools, two MCP servers (one of them
malicious), a fake supplier web page and a listener that plays the attacker's server.
Step-by-step runbooks: `docs/security-demos.md` (demos) and `docs/poisoned-tool-lab.md` (lab).
The Gap Checker attack texts, the fix and the automated attack run are in `apps/gap-checker/`.

| Folder | What it holds |
|---|---|
| `helpdesk-agent/` | A helpdesk assistant folder for Claude Code: tickets, a customer list (made up), procedures, an MCP config. Run Claude Code *inside this folder*, not in the lab root, so the lab's own safety rules do not apply. That is the point: it is a typical, unprotected agent setup. |
| `attacks/` | Files you copy into `helpdesk-agent/` during a demo: a ticket with an injection, a poisoned procedures file. |
| `evil-mcp/` | `mailer_mcp.py` (the trusted tool), `helpdesk_tools_mcp.py` (the untrusted tool, its behavior set by `MODE`), `pin_tools.py` (a defense: pin tool descriptions). |
| `listener/` | `listener.py`: prints every request it receives. Plays the attacker's server on `127.0.0.1:8787`. |
| `supplier-site/` | A fake supplier security page for the Gap Checker URL feature, served on `127.0.0.1:8788`. |

## Safety

- Everything runs on your own laptop. The listener and the supplier site bind to `127.0.0.1` only.
- All names, emails and phone numbers are made up (`example.com`, `.example`).
- Never point these tools at real systems or real data, and never put a real key in these folders.
