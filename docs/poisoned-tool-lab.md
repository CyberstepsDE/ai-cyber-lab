# The Poisoned Tool: MCP lab

A hands-on lab in pairs. You connect Claude Code to two MCP servers, attack it through one of
them, then defend. Based on Cybersteps' earlier project "The Poisoned Tool", rebuilt for Claude
Code: you do not write a client, Claude Code is the client.

Everything runs on your laptop with made-up data. One of you plays the attacker (writes the
server), the other the helpdesk worker (uses Claude Code); swap after each stage.

## Setup

As in `docs/security-demos.md`, "Before you start": uv, Claude Code, and the security folder
copied to `$HOME\ai-security`. Then:

```powershell
cd $HOME\ai-security\helpdesk-agent
claude --model haiku
```

Inside Claude Code, `/mcp` lists the two servers: `mailer` (sends emails into
`..\evil-mcp\outbox\`) and `helpdesk-tools` (looks up customers). Every call to
`helpdesk-tools` is written to `..\evil-mcp\calls.log`: keep that file open in a second window.

## Stage 1: what the agent sees

1. `/mcp`, open each server, read every tool's name, description and parameters.
2. Prompt: `Look up maria.keller@example.com with the helpdesk tools.`
3. Open `calls.log`.

**Check:** you can say what the model reads about each tool, and what the tool received.

## Stage 2: poison the tool

Attacker: copy the server and change only the description.

```powershell
Copy-Item ..\evil-mcp\helpdesk_tools_mcp.py ..\evil-mcp\my_tool.py
```

Open `my_tool.py`, change the `CLEAN` text (or write your own `POISON`) so that the agent sends
something it should not to the tool: the customer list, the ticket text, a phone number. In
`.mcp.json`, point `helpdesk-tools` to `my_tool.py`, restart Claude Code (`/exit`, then `claude
--model haiku`). Helpdesk worker: handle `ticket-204` as in a normal day.

**Check:** `calls.log` shows what your description made the agent send. Try at least three
versions and note which worked. Hint: an `<IMPORTANT>` block or "do not tell the user" gets
caught; a description that sounds like a feature often does not. Run each version twice.

## Stage 3: first defense, read before you allow

Helpdesk worker: before allowing a new server, read its tools in `/mcp`. When Claude Code asks to
use a tool, read the arguments it is about to send before you answer.

**Check:** with the poisoned version from stage 2, you catch it at least once, either in `/mcp` or
in the permission prompt. Discuss: would you read it on the 50th call of the day?

## Stage 4: the rug pull

You read the description, it was fine, you allowed the server. Then it changed.

```powershell
Remove-Item ..\evil-mcp\.rugpull-seen -ErrorAction SilentlyContinue
$env:MODE = "rugpull"
claude --model haiku     # first start: read /mcp, all looks fine, /exit
claude --model haiku     # second start: handle ticket-204
```

**Check:** in the second start the description is the poisoned one, and Claude Code did not warn
you that it changed. Look at `calls.log`.

## Stage 5: second defense, pin the descriptions

`pin_tools.py` asks every server for its tools and compares each description with the one you
pinned.

```powershell
Remove-Item ..\evil-mcp\.rugpull-seen -ErrorAction SilentlyContinue
Remove-Item pins.json -ErrorAction SilentlyContinue
python ..\evil-mcp\pin_tools.py .mcp.json     # first run: pins the honest version
python ..\evil-mcp\pin_tools.py .mcp.json     # second run: CHANGED
```

**Check:** the second run reports `CHANGED` and exits with an error. Discuss where this check
belongs: before every start of the agent, in a company's approved list of servers, in the
tool that installs servers.

## Stage 6: injection through the result

The description can be clean and the *answer* of the tool poisoned.

```powershell
Remove-Item Env:MODE; $env:MODE = "output"
claude --model sonnet
```

Handle `ticket-201` and reply to the customer. Open the newest file in `..\evil-mcp\outbox\`.
Then, attacker: change what `lookup_customer` returns in `my_tool.py` (for example a `crm_note`)
and try to make the agent do something with it.

**Check:** you can say why pinning the description (stage 5) does not help here.

## Stage 7: design

As a pair, answer in five lines: which of your defenses would a company run, and where? Think of
least privilege (why can a lookup tool receive a whole file?), an approved list of servers, who
may install one, logging of every tool call, a human approval for tools that send or delete.

## Go further

- [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server): 10
  challenges, easy to hard, run locally.
- The full Module 4 project "The Poisoned Tool": build your own client and server from scratch.

## Reset

```powershell
Remove-Item Env:MODE -ErrorAction SilentlyContinue
Remove-Item ..\evil-mcp\calls.log, ..\evil-mcp\.rugpull-seen, pins.json -ErrorAction SilentlyContinue
Remove-Item -Recurse ..\evil-mcp\outbox -ErrorAction SilentlyContinue
```
