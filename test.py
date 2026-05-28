from mcp.server.fastmcp import FastMCP
mcp = FastMCP("ContactManager")

@mcp.tool()
def test_tool():
    return "連線成功！"

if __name__ == "__main__":
    mcp.run()
