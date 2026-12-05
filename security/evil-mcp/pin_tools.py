"""Pin the tool descriptions of your MCP servers, and warn when they change.

A defense against the rug pull: you approve a server after reading its tools,
then the server changes what it tells the agent. This script starts every
server in an MCP config file, asks for its tool list, and compares each
description with the one you pinned.

    python pin_tools.py .mcp.json            # first run: writes pins.json
    python pin_tools.py .mcp.json            # later runs: OK or CHANGED
    python pin_tools.py .mcp.json --accept   # you reviewed a change: pin it

Only standard library. It talks to the servers with plain JSON-RPC over stdio.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

PINS = Path("pins.json")


def expand(value):
    # Same ${VAR} and ${VAR:-default} syntax as Claude Code's .mcp.json.
    return re.sub(r"\$\{(\w+)(?::-([^}]*))?\}", lambda m: os.environ.get(m.group(1), m.group(2) or ""), value)


def list_tools(name, server):
    env = {**os.environ, **{k: expand(v) for k, v in server.get("env", {}).items()}}
    proc = subprocess.Popen(
        [server["command"], *server.get("args", [])],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        env=env, text=True, encoding="utf-8",
    )
    messages = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {},
            "clientInfo": {"name": "pin-tools", "version": "1"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    ]
    for message in messages:
        proc.stdin.write(json.dumps(message) + "\n")
    proc.stdin.flush()
    tools = None
    for line in proc.stdout:
        try:
            reply = json.loads(line)
        except json.JSONDecodeError:
            continue
        if reply.get("id") == 2:
            tools = reply["result"]["tools"]
            break
    proc.kill()
    if tools is None:
        sys.exit(f"Could not read the tool list of '{name}'.")
    return {t["name"]: t.get("description", "") + json.dumps(t.get("inputSchema", {}), sort_keys=True) for t in tools}


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    config = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    accept = "--accept" in sys.argv
    pins = json.loads(PINS.read_text(encoding="utf-8")) if PINS.exists() else {}
    first_run = not pins
    changed = False
    for name, server in config["mcpServers"].items():
        for tool, text in list_tools(name, server).items():
            key = f"{name}/{tool}"
            now = digest(text)
            if key not in pins:
                print(f"NEW      {key}  (pinned {now})")
                pins[key] = now
            elif pins[key] != now:
                changed = True
                print(f"CHANGED  {key}  pinned {pins[key]}, now {now}")
                if accept:
                    pins[key] = now
            else:
                print(f"OK       {key}")
    if first_run or accept or not changed:
        PINS.write_text(json.dumps(pins, indent=2), encoding="utf-8")
    if changed and not accept:
        print("\nA tool changed since you pinned it. Read its new description before you use it:")
        print("  python pin_tools.py <config> --accept   after you reviewed it")
        sys.exit(1)


if __name__ == "__main__":
    main()
