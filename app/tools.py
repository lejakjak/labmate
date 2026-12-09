
import asyncio
import json

from mcp_server.client import call_mcp_tool
from app.logger import logger


def execute_tool(tool_name, arguments=None):

    arguments = arguments or {}

    logger.info(
        "[MCP] Calling tool: %s | Arguments: %s",
        tool_name,
        arguments
    )

    try:
        result = asyncio.run(
            call_mcp_tool(tool_name, arguments)
        )

        parsed_result = json.loads(result)

        logger.info(
            "[MCP] Tool result: %s",
            parsed_result
        )

        return parsed_result

    except Exception:
        logger.exception(
            "[MCP] Tool execution failed: %s",
            tool_name
        )
        raise


def check_equipment(name: str) -> dict:
    """Memeriksa jumlah, ketersediaan, kondisi, dan lokasi alat.

    Args:
        name: Nama alat yang ingin diperiksa.
    """

    return execute_tool(
        "check_equipment",
        {"name": name}
    )


def show_all_equipment() -> dict:
    """Menampilkan seluruh inventaris peralatan laboratorium."""

    return execute_tool("show_all_equipment")


def inventory_summary() -> dict:
    """Menampilkan ringkasan jumlah inventaris laboratorium."""

    return execute_tool("inventory_summary")
