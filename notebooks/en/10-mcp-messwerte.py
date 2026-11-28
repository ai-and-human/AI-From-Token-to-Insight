"""MCP server (Python SDK v2) for Section 10.5 of the LLM textbook.

Requirements: Python >= 3.11 and 'mcp[cli]' (version 2.x).
The server provides only a local calculation tool.

Test using MCP Inspector in a terminal:
    mcp dev 10-mcp-messwerte.py

Launching 'python 10-mcp-messwerte.py' directly starts a stdio server
that waits for messages from an MCP client.
"""

import math
from mcp.server import MCPServer

mcp = MCPServer("Inference comparison")


@mcp.tool()
def berechne_vergleich(q4: float, q5: float) -> dict[str, float]:
    """Compares two positive token rates as a percentage.

    Args:
        q4: Token rate of quantization variant Q4 (tokens/s).
        q5: Token rate of quantization variant Q5 (tokens/s).
    """
    if not all(math.isfinite(x) and x > 0 for x in (q4, q5)):
        raise ValueError("Invalid token rate: both values must be finite and positive")

    differenz = (q4 - q5) / q5 * 100
    return {"differenz_prozent": round(differenz, 1)}


if __name__ == "__main__":
    mcp.run()  # Default transport: stdio
