"""
Basic utility tools for the MCP server.
"""

import logging

from . import mcp


@mcp.tool()
async def echo(text: str) -> str:
    """Echo back the input text.

    Args:
        text: The text to echo back
    """
    logging.info(f"Echo called with text: {text!r}")
    return f"Echo: {text}"
