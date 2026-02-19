import os
from mcp.server.fastmcp import FastMCP
from dhanhq import dhanhq
from delta_rest_client import DeltaRestClient

mcp = FastMCP("Trading Server", stateless_http=True)

# Dhan
dhan = dhanhq(os.environ["DHAN_CLIENT_ID"], os.environ["DHAN_ACCESS_TOKEN"])

# Delta Exchange
delta = DeltaRestClient(
    base_url=os.environ.get("DELTA_BASE_URL", "https://api.india.delta.exchange"),
    api_key=os.environ["DELTA_API_KEY"],
    api_secret=os.environ["DELTA_API_SECRET"]
)

@mcp.tool()
def dhan_holdings(): return dhan.get_holdings()

@mcp.tool()
def dhan_positions(): return dhan.get_positions()

@mcp.tool()
def dhan_funds(): return dhan.get_fund_limits()

@mcp.tool()
def dhan_place_order(security_id: str, exchange: str, qty: int,
                     order_type: str, txn_type: str, price: float = 0):
    return dhan.place_order(security_id=security_id, exchange_segment=exchange,
        transaction_type=txn_type, quantity=qty, order_type=order_type,
        product_type="CNC", price=price)

@mcp.tool()
def delta_balances(): return delta.get_balances()

@mcp.tool()
def delta_positions(): return delta.get_positions()

@mcp.tool()
def delta_ticker(symbol: str): return delta.get_ticker(symbol)

@mcp.tool()
def delta_place_order(product_id: int, size: int, side: str,
                      order_type: str = "market_order"):
    return delta.place_order(product_id=product_id, size=size,
                             side=side, order_type=order_type)

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
```

**Step 2 — Add requirements.txt**
```
mcp
dhanhq
delta-rest-client