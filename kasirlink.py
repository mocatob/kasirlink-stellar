#!/usr/bin/env python3
"""KasirLink: shareable Stellar payment links for small shops.

Merchant creates an invoice (amount in XLM, memo = invoice id). Customer pays
via a SEP-7 URI in any Stellar wallet. Merchant verifies settlement by
querying Horizon for a payment to the merchant account carrying that memo.
Testnet by default; no keys are stored by this tool.
"""
import argparse, json, sys, urllib.parse, urllib.request

HORIZON = {"testnet": "https://horizon-testnet.stellar.org",
           "public": "https://horizon.stellar.org"}

def make_link(destination: str, amount: str, invoice_id: str, msg: str = "") -> str:
    if not destination.startswith("G") or len(destination) != 56:
        raise ValueError("destination must be a Stellar public key (G..., 56 chars)")
    if len(invoice_id.encode()) > 28:
        raise ValueError("invoice_id memo must be <= 28 bytes")
    amt = float(amount)
    if amt <= 0:
        raise ValueError("amount must be positive")
    q = {"destination": destination, "amount": f"{amt:.7f}".rstrip("0").rstrip("."),
         "memo": invoice_id, "memo_type": "MEMO_TEXT"}
    if msg:
        q["msg"] = msg[:300]
    return "web+stellar:pay?" + urllib.parse.urlencode(q)

def verify(network: str, destination: str, invoice_id: str, min_amount: str) -> dict:
    url = f"{HORIZON[network]}/accounts/{destination}/payments?order=desc&limit=50"
    with urllib.request.urlopen(url, timeout=30) as r:
        records = json.load(r)["_embedded"]["records"]
    for rec in records:
        if rec.get("type") != "payment" or rec.get("to") != destination:
            continue
        tx_url = rec["_links"]["transaction"]["href"]
        with urllib.request.urlopen(tx_url, timeout=30) as r:
            tx = json.load(r)
        if tx.get("memo") == invoice_id and float(rec["amount"]) >= float(min_amount):
            return {"paid": True, "tx_hash": tx["hash"], "amount": rec["amount"],
                    "from": rec["from"], "ledger": tx["ledger"]}
    return {"paid": False, "tx_hash": None}

def main() -> int:
    p = argparse.ArgumentParser(prog="kasirlink")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("link"); a.add_argument("destination"); a.add_argument("amount")
    a.add_argument("invoice_id"); a.add_argument("--msg", default="")
    b = sub.add_parser("verify"); b.add_argument("destination"); b.add_argument("invoice_id")
    b.add_argument("min_amount"); b.add_argument("--network", default="testnet", choices=list(HORIZON))
    args = p.parse_args()
    if args.cmd == "link":
        print(make_link(args.destination, args.amount, args.invoice_id, args.msg))
    else:
        print(json.dumps(verify(args.network, args.destination, args.invoice_id, args.min_amount), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
