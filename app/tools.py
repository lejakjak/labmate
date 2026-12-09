import asyncio
import json

from mcp_server.client import call_mcp_tool


def check_equipment(name: str) -> dict:
    """Memeriksa jumlah, ketersediaan, kondisi, dan lokasi alat laboratorium.

    Args:
        name: Nama alat yang ingin diperiksa.
    """
    result = asyncio.run(
        call_mcp_tool(
            "check_equipment",
            {"name": name}
        )
    )

    return json.loads(result)


def show_all_equipment() -> dict:
    """Menampilkan seluruh daftar inventaris peralatan laboratorium."""

    result = asyncio.run(
        call_mcp_tool("show_all_equipment")
    )

    return json.loads(result)


def inventory_summary() -> dict:
    """Menampilkan jumlah total alat, tersedia, dipinjam, dan rusak."""

    result = asyncio.run(
        call_mcp_tool("inventory_summary")
    )

    return json.loads(result)
