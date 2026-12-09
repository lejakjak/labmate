from mcp.server.fastmcp import FastMCP

from database.queries import (
    get_equipment,
    list_equipment,
    get_inventory_summary
)

mcp = FastMCP("LabMate Inventory")


@mcp.tool()
def check_equipment(name: str) -> dict:
    """
    Memeriksa jumlah, ketersediaan, kondisi,
    dan lokasi peralatan laboratorium.
    """

    results = get_equipment(name)

    return {
        "found": bool(results),
        "equipment": results,
        "source": "database/labmate.db",
        "data_type": "simulasi"
    }


@mcp.tool()
def show_all_equipment() -> dict:
    """
    Menampilkan seluruh inventaris
    peralatan laboratorium.
    """

    return {
        "equipment": list_equipment(),
        "source": "database/labmate.db",
        "data_type": "simulasi"
    }


@mcp.tool()
def inventory_summary() -> dict:
    """
    Menampilkan ringkasan jumlah seluruh peralatan,
    alat tersedia, dipinjam, dan rusak.
    """

    return {
        "summary": get_inventory_summary(),
        "source": "database/labmate.db",
        "data_type": "simulasi"
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
