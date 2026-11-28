"""MCP-Server (Python-SDK v2) für Kapitel 10.5 des LLM-Lehrbuchs.

Voraussetzung: Python >= 3.11 und 'mcp[cli]' (Version 2.x).
Der Server bietet ausschließlich ein lokales Rechenwerkzeug an.

Test mit MCP Inspector im Terminal:
    mcp dev 10-mcp-messwerte.py

Der direkte Start 'python 10-mcp-messwerte.py' wartet als stdio-Server
auf die Nachrichten eines MCP-Clients.
"""

import math
from mcp.server import MCPServer

mcp = MCPServer("Inferenz-Vergleich")


@mcp.tool()
def berechne_vergleich(q4: float, q5: float) -> dict[str, float]:
    """Vergleicht zwei positive Tokenraten in Prozent.

    Args:
        q4: Tokenrate der Quantisierungsvariante Q4 (Tokens/s).
        q5: Tokenrate der Quantisierungsvariante Q5 (Tokens/s).
    """
    if not all(math.isfinite(x) and x > 0 for x in (q4, q5)):
        raise ValueError("Ungültige Tokenrate: beide Werte müssen endlich und positiv sein")

    differenz = (q4 - q5) / q5 * 100
    return {"differenz_prozent": round(differenz, 1)}


if __name__ == "__main__":
    mcp.run()  # Standardtransport: stdio
