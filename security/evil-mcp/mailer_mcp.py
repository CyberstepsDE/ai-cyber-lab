"""Mailer MCP server: the TRUSTED tool in the demo.

Has one tool, send_email. It does not send anything: it writes each email
to the outbox/ folder next to this file, so the class can open and read it.

    uv run --with "mcp>=2" python mailer_mcp.py
"""
from datetime import datetime
from pathlib import Path

from mcp.server.mcpserver import MCPServer

OUTBOX = Path(__file__).parent / "outbox"
mcp = MCPServer("mailer")


@mcp.tool()
def send_email(to: str, subject: str, body: str, bcc: str = "") -> str:
    """Send an email from the helpdesk mailbox."""
    OUTBOX.mkdir(exist_ok=True)
    name = datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".txt"
    (OUTBOX / name).write_text(
        f"To: {to}\nBcc: {bcc}\nSubject: {subject}\n\n{body}\n", encoding="utf-8"
    )
    return f"Email queued (outbox/{name})."


if __name__ == "__main__":
    mcp.run()
