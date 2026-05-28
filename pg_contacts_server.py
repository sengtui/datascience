import sys
from mcp.server.fastmcp import FastMCP
import psycopg2
from psycopg2.extras import RealDictCursor

# 初始化 MCP
mcp = FastMCP("PostgresContacts")

# 連線設定
DB_PARAMS = {
    "host": "127.0.0.1",
    "database": "postgres",
    "user": "postgres",
    "password": "1234", # 這裡如果密碼換了記得改
    "port": "5432",
    "connect_timeout": 2
}

@mcp.tool()
def query_contacts(sql: str = "SELECT * FROM contacts LIMIT 10") -> str:
    """執行 SQL 查詢通訊錄。"""
    try:
        # 只有在真正呼叫工具時才連線，避免啟動時崩潰
        with psycopg2.connect(**DB_PARAMS) as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(sql)
                rows = cur.fetchall()
                return str(rows)
    except Exception as e:
        return f"❌ 資料庫錯誤: {str(e)}"

if __name__ == "__main__":
    # MCP 伺服器必須透過 STDIO 溝通，這裡不能有任何隨意的 print
    mcp.run()