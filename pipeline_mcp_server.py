"""MCP server that exposes a small sales data pipeline to an AI agent."""
import csv
from collections import Counter
from pathlib import Path

from mcp.server import MCPServer

DATA_FILE = Path(__file__).with_name("sales.csv")
mcp = MCPServer("sales-pipeline")


def load_orders() -> list[dict]:
    """Read the sales CSV and convert amount to a number."""
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        row["amount"] = float(row["amount"])
    return rows


@mcp.tool()
def pipeline_status() -> dict:
    """Return row count, completed revenue, and orders by city."""
    orders = load_orders()
    completed = [row for row in orders if row["status"] == "completed"]
    return {
        "total_orders": len(orders),
        "completed_orders": len(completed),
        "completed_revenue_inr": sum(row["amount"] for row in completed),
        "orders_by_city": dict(Counter(row["city"] for row in orders)),
    }


@mcp.tool()
def city_revenue(city: str) -> dict:
    """Return completed revenue and order count for one city."""
    orders = [
        row for row in load_orders()
        if row["city"].lower() == city.strip().lower()
        and row["status"] == "completed"
    ]
    return {
        "city": city.strip().title(),
        "completed_orders": len(orders),
        "completed_revenue_inr": sum(row["amount"] for row in orders),
    }


@mcp.tool()
def top_orders(limit: int = 3) -> list[dict]:
    """Return the highest-value completed orders."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    orders = [row for row in load_orders() if row["status"] == "completed"]
    orders.sort(key=lambda row: row["amount"], reverse=True)
    return orders[:limit]


if __name__ == "__main__":
    mcp.run(transport="stdio")
