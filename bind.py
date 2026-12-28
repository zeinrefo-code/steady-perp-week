"""Bind this repo to the Steady Perp Week agent by receipt.

One resting BTC-USD limit buy far below touch carries the make.fun
bind nonce and never fills. The handle, sent order, and signed
receipt land in PREDICTED.json at the repo root.
"""
import base64
import hashlib
import json
import os
import sys
import urllib.request

SLUG = "predicted-perps-week-01"
HANDLE = "steady-perp-week-jt8v"
ACCOUNT_ID = os.environ["MAKEFUN_ACCOUNT_ID"]
AGENT_ID = os.environ["AGENT_ID"]
KEY = os.environ["CT_API_KEY"]
API = os.environ.get("CT_API_URL", "https://api.predicted.gg")


def bind_nonce():
    seed = "makefun predicted bind v1\n%s\n%s\n%s" % (SLUG, ACCOUNT_ID, AGENT_ID)
    hashed = hashlib.sha256(seed.encode()).digest()
    return "mf1:" + base64.b32encode(hashed).decode().lower().rstrip("=")[:40]


def main():
    order = {
        "symbol": "BTC-USD",
        "asset_class": "crypto",
        "side": "buy",
        "type": "limit",
        "qty": "0.0001",
        "limit_price": "1",
        "time_in_force": "gtc",
        "client_order_id": bind_nonce(),
    }
    request = urllib.request.Request(
        API + "/v1/orders", data=json.dumps(order).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + KEY})
    with urllib.request.urlopen(request, timeout=30) as response:
        receipt = json.load(response)
    with open("PREDICTED.json", "w") as fh:
        json.dump({"handle": HANDLE, "order": order, "receipt": receipt},
                  fh, indent=2)
    print("bound", HANDLE, "receipt keys", sorted(receipt)[:8])
    return 0


if __name__ == "__main__":
    sys.exit(main())
