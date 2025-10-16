# Product Catalog Lab

This lab implements a simple Product Catalog API using FastAPI and exposes it as AI-callable tools using FastMCP (MCP server).

## Files

- `main.py` - FastAPI application with endpoints:
  - GET /products
  - GET /products/{product_id}
- `mcp_server.py` - FastMCP server exposing two tools: `list_products` and `get_product`.
- `requirements.txt` - Python dependencies.

## Quick start

1. Create and activate a virtual environment (Linux/macOS):

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the FastAPI server (port 8000):

```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Open http://127.0.0.1:8000/docs to view Swagger UI.

4. In a second terminal (with the same venv activated), run the MCP server:

```bash
python mcp_server.py
```

By default FastMCP will publish the server for AI clients to discover. Adjust the `mcp_server.py` if you need a specific host/port.

## Test with curl

List products:

```bash
curl http://127.0.0.1:8000/products
```

Get product by id:

```bash
curl http://127.0.0.1:8000/products/1
```

## Notes and next steps

- The provided `products_db` is an in-memory list for demo purposes. Replace it with a real database for production.
- Add a POST /products endpoint and try excluding it from MCP exposure as an exercise.
- When integrating with Claude Desktop, point the MCP command to your Python executable and `mcp_server.py` script as described in the lab instructions.
