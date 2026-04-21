'''
from mcp.server.fastmcp import FastMCP
import requests
import uvicorn
import sys

mcp = FastMCP("Gemma AI Server")

@mcp.tool()
def ask_gemma(prompt: str) -> str:
    """Ask anything to local Gemma 4 model"""
    response = requests.post(
        "http://localhost:8000/ask",
        params={"prompt": prompt}
    )
    return response.json()["response"]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "sse":
        # Ngrok ke liye SSE mode
        app = mcp.sse_app()
        uvicorn.run(app, host="0.0.0.0", port=8001)
    else:
        # Claude Desktop ke liye stdio mode
        mcp.run(transport="stdio")
        '''

from mcp.server.fastmcp import FastMCP
import requests
import uvicorn

mcp = FastMCP("Gemma AI Server")

@mcp.tool()
def ask_gemma(prompt: str) -> str:
    """Ask anything to local Gemma 4 model"""
    response = requests.post(
        "http://localhost:8000/ask",
        params={"prompt": prompt}
    )
    return response.json()["response"]


app = mcp.sse_app()



if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8002,   
    )