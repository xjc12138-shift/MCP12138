from mcp.server.fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP('data-tool-xjc')

@mcp.tool()
def get_time():
    """返回当前的年月日,格式YYYY-MM-DD"""
    return datetime.now().strftime('%Y-%m-%d')

if __name__ == '__main__':
    mcp.run()
