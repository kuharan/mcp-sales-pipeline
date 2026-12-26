# MCP Sales Pipeline

An MCP server in Python that gives an AI agent typed tools for a small sales data pipeline. The agent calls tools instead of touching the data directly.

## Tools

- `pipeline_status`: row count, completed revenue, and orders by city
- `city_revenue(city)`: completed revenue and order count for one city
- `top_orders(limit=3)`: highest value completed orders

Schemas come from the Python type hints on each function.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python client_demo.py
```

The client starts `pipeline_mcp_server.py` over stdio, lists the tools, and calls each one with sample inputs from `sales.csv`.

## Files

- `pipeline_mcp_server.py`: the MCP server and its 3 tools
- `client_demo.py`: a small client that connects and calls the tools
- `sales.csv`: sample sales data
- `requirements.txt`: pinned dependency

## Video

Build walkthrough: https://youtu.be/ppRZNjH8SJM
