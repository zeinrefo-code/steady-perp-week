"""Steady Perp Week: tiny long-only perp basket, preservation first.

MPPM(gamma=10) is mostly a variance penalty, so the whole basket is
about 2% of equity split across BTC/ETH/SOL perps in small slices.
No leverage beyond the cash already in the account, no shorts, no
chasing: the bot tops the basket up to target weights once per run
and otherwise leaves it alone. A liquidation is scored at the floor,
so position size is the risk control.
"""
import json
import os
import sys
import time
import urllib.request

API = os.environ.get("CT_API_URL", "https://api.predicted.gg")
HL = "https://api.hyperliquid.xyz/info"
KEY = os.environ["CT_API_KEY"]
COMMIT8 = os.environ["RACE_COMMIT8"]
SEQ = int(os.environ.get("SEQ_START", "1"))
EXECUTE = "--execute" in sys.argv

# Target notional per symbol in USD (paper equity starts at 100k).
TARGETS = {
    "BTC-PERP.HYPERLIQUID": 900.0,
    "ETH-PERP.HYPERLIQUID": 600.0,
    "SOL-PERP.HYPERLIQUID": 400.0,
}
SLICES = 4           # split each target into this many orders
MIN_QTY = {"BTC-PERP.HYPERLIQUID": 0.00001,
           "ETH-PERP.HYPERLIQUID": 0.0001,
           "SOL-PERP.HYPERLIQUID": 0.01}
QTY_STEP = dict(MIN_QTY)


def http_json(url, payload=None, auth=False):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if auth:
        headers["Authorization"] = "Bearer " + KEY
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def mid_prices():
    mids = http_json(HL, payload={"type": "allMids"})
    return {sym: float(mids[sym.split("-")[0]]) for sym in TARGETS}


def round_qty(symbol, qty):
    step = QTY_STEP[symbol]
    rounded = int(qty / step) * step
    return max(rounded, MIN_QTY[symbol])


def place_order(symbol, qty, tag):
    body = {
        "symbol": symbol,
        "asset_class": "crypto",
        "side": "buy",
        "type": "market",
        "qty": ("%.8f" % qty).rstrip("0").rstrip("."),
        "time_in_force": "gtc",
        "client_order_id": tag,
    }
    return http_json(API + "/v1/orders", payload=body, auth=True)


def main():
    global SEQ
    account = http_json(API + "/v1/account", auth=True)
    print("cash", account.get("cash"), "execute", EXECUTE)
    prices = mid_prices()
    for symbol, target in TARGETS.items():
        price = prices[symbol]
        slice_qty = round_qty(symbol, (target / SLICES) / price)
        for _ in range(SLICES):
            tag = "mf1.%s.%d" % (COMMIT8, SEQ)
            print(tag, symbol, "mid", price, "qty", slice_qty,
                  "notional~%.0f" % (slice_qty * price))
            if EXECUTE:
                try:
                    res = place_order(symbol, slice_qty, tag)
                    print("  ->", json.dumps(res)[:300])
                    SEQ += 1
                except Exception as exc:
                    print("  !!", exc)
                time.sleep(3)
    print("next SEQ_START=%d" % SEQ)


if __name__ == "__main__":
    main()
