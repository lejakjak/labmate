import asyncio
import json

from mcp_server.client import call_mcp_tool
from app.logger import logger
from app.activity import record_tool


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

        record_tool(
            name=tool_name,
            arguments=arguments,
            result=parsed_result,
            success=True
        )

        logger.info(
            "[MCP] Tool result: %s",
            parsed_result
        )

        return parsed_result

    except Exception as error:

        logger.exception(
            "[MCP] Tool execution failed: %s",
            tool_name
        )

        record_tool(
            name=tool_name,
            arguments=arguments,
            result=None,
            success=False
        )

        return {
            "error": "Data inventaris gagal diperiksa."
        }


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
