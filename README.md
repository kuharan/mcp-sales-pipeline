# MCP Sales Pipeline

![Editor and terminal](screenshot.jpg)

An MCP server in Python that gives an AI agent typed tools for a small sales data pipeline.

It uses `MCPServer` from the official Model Context Protocol Python SDK (`mcp[cli]==2.4.1`) over stdio and exposes 3 tools:

- `pipeline_status`: total orders, completed orders, completed revenue
- `city_revenue(city)`: completed orders and revenue for one city
- `top_orders(limit)`: the highest-value completed orders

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
