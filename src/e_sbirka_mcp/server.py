"""FastMCP server pro Veřejné API e-Legislativy / e-Sbírky."""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv
from fastmcp import FastMCP

from . import tools

# Načti .env z working dir i z kořene balíčku
load_dotenv()
load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")


mcp = FastMCP("e-sbirka")

for fn in tools.TOOLS:
    mcp.tool(fn)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
