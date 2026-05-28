from mcp.server.fastmcp import FastMCP
import sys

mcp = FastMCP("DebugServer")

@mcp.tool()
def echo(text: str) -> str:
    return f"你說了: {text}"

if __name__ == "__main__":
    print("MCP 伺服器啟動中...", file=sys.stderr)
    mcp.run()
