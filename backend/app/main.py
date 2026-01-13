from fastapi import FastAPI
from app.mcp_server import mcp

app = FastAPI(title="Meal Plan API")

# Connect MCP to FastAPI so it's accessible at /mcp
mcp_app = mcp.http_app(path="/mcp")
app.mount("/mcp", mcp_app)

@app.get("/")
def read_root():
    return {"message": "Meal Plan Backend is Running"}