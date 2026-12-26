# KasirLink

Shareable Stellar payment links for small shops and kasir (cashier) workflows.
A merchant turns an invoice into one SEP-7 payment link; the customer pays in
any Stellar wallet; the merchant verifies settlement on Horizon by invoice
memo. No seed phrases, no stored keys, testnet by default.

Built for Stellar Hacks: Full Orbit (DoraHacks), Dec 2026. Honest scope:
working CLI core (link generation + on-chain verification), no hosted UI yet.

## How to run
```bash
python3 kasirlink.py link <MERCHANT_G_ADDRESS> 1.5 KASIR-20261226-01 --msg "KasirLink demo"
python3 kasirlink.py verify <MERCHANT_G_ADDRESS> KASIR-20261226-01 1.5 --network testnet
python3 -m unittest discover tests -v
```
No environment variables, no secrets. Python 3 stdlib only for the CLI.

## Testnet proof (26 Dec 2026)
See `testnet-evidence.json`: friendbot-funded ephemeral testnet accounts,
1.5 XLM payment with memo `KASIR-20261226-01`, tx
`3148fd059091c77b37a8dfc8e9acb797048868314f319e548d70a5d9cc85a8dc`,
ledger 6456081, `verify` returned paid=true for the same hash.
Merchant: GDSEJTKMTNKR5RYVTAXG7E4SI24IPRS4PJFC44Z35NNQUTOEGBTGHK5N

## Who it is for
Indonesian small shops already using a phone kasir who want a payment link
they can paste into chat, with automatic paid/not-paid checking instead of
screenshot proof. Next: hosted invoice page, QR rendering, stablecoin assets.
