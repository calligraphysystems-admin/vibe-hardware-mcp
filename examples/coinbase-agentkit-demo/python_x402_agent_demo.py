#!/usr/bin/env python3
"""
Standalone Python x402 v2 EIP-3009 Client for Calligraphy EDA
=============================================================
Probes `https://calligraphyeda.com/api/v1/x402/impedance`, decodes the base64
`PAYMENT-REQUIRED` header, and (when `--pay` is passed with `EVM_PRIVATE_KEY`)
signs a gasless EIP-3009 `TransferWithAuthorization` for Base Mainnet USDC and
settles automatically via `PAYMENT-SIGNATURE`.

Default safe mode (`--probe-only`): spends $0.00 and shows the live 402 contract.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.request

IMPEDANCE_URL = "https://calligraphyeda.com/api/v1/x402/impedance"
DEFAULT_PAYLOAD = {
    "structure": "microstrip",
    "w_bot_mm": 0.30,
    "h_sub_mm": 0.18,
    "er_sub": 4.2,
    "t_um": 35.0,
    "freq_ghz": 2.45,
    "include_fab_corners": True,
}


def decode_b64_json(raw: str) -> dict:
    padded = raw.strip() + ("=" * (-len(raw.strip()) % 4))
    return json.loads(base64.b64decode(padded).decode("utf-8"))


def probe_402(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "CalligraphyPythonX402Demo/2.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return {"status": resp.status, "body": json.loads(resp.read().decode("utf-8"))}
    except urllib.error.HTTPError as exc:
        body = json.loads(exc.read().decode("utf-8"))
        hdrs = {k.lower(): v for k, v in exc.headers.items()}
        pr_hdr = hdrs.get("payment-required", "")
        decoded_hdr = decode_b64_json(pr_hdr) if pr_hdr else body
        return {"status": exc.code, "payment_required": decoded_hdr, "has_header": bool(pr_hdr)}


def sign_eip3009_v2(private_key: str, challenge: dict) -> str:
    from eth_account import Account

    acct = Account.from_key(private_key)
    offer = challenge["accepts"][0]
    amount_atomic = int(offer["amount"])
    pay_to = offer["payTo"]
    asset = offer["asset"]
    chain_id = int(str(offer.get("network", "eip155:8453")).split(":")[-1])
    extra = offer.get("extra") or {"name": "USD Coin", "version": "2"}
    now = int(time.time())
    valid_after = 0
    valid_before = now + int(offer.get("maxTimeoutSeconds", 120))
    nonce_hex = "0x" + secrets.token_hex(32)

    typed_msg = {
        "types": {
            "EIP712Domain": [
                {"name": "name", "type": "string"},
                {"name": "version", "type": "string"},
                {"name": "chainId", "type": "uint256"},
                {"name": "verifyingContract", "type": "address"},
            ],
            "TransferWithAuthorization": [
                {"name": "from", "type": "address"},
                {"name": "to", "type": "address"},
                {"name": "value", "type": "uint256"},
                {"name": "validAfter", "type": "uint256"},
                {"name": "validBefore", "type": "uint256"},
                {"name": "nonce", "type": "bytes32"},
            ],
        },
        "primaryType": "TransferWithAuthorization",
        "domain": {
            "name": extra.get("name", "USD Coin"),
            "version": extra.get("version", "2"),
            "chainId": chain_id,
            "verifyingContract": asset,
        },
        "message": {
            "from": acct.address,
            "to": pay_to,
            "value": amount_atomic,
            "validAfter": valid_after,
            "validBefore": valid_before,
            "nonce": bytes.fromhex(nonce_hex[2:]),
        },
    }
    signed = acct.sign_typed_data(full_message=typed_msg)
    envelope = {
        "x402Version": 2,
        "resource": challenge["resource"],
        "accepted": offer,
        "payload": {
            "signature": "0x" + signed.signature.hex(),
            "authorization": {
                "from": acct.address,
                "to": pay_to,
                "value": str(amount_atomic),
                "validAfter": str(valid_after),
                "validBefore": str(valid_before),
                "nonce": nonce_hex,
            },
        },
    }
    return base64.b64encode(json.dumps(envelope, separators=(",", ":")).encode("utf-8")).decode("ascii")


def main() -> int:
    ap = argparse.ArgumentParser(description="Calligraphy EDA x402 v2 EIP-3009 Demo")
    ap.add_argument("--url", default=IMPEDANCE_URL)
    ap.add_argument("--probe-only", action="store_true", help="Inspect live HTTP 402 contract without paying")
    ap.add_argument("--pay", action="store_true", help="Sign EIP-3009 Base USDC authorization from EVM_PRIVATE_KEY and settle")
    args = ap.parse_args()

    res = probe_402(args.url)
    print("Step 1 -> HTTP", res["status"], "| PAYMENT-REQUIRED header present:", res.get("has_header"))
    challenge = res.get("payment_required") or {}
    if challenge.get("accepts"):
        offer = challenge["accepts"][0]
        print(f"Step 2 -> Offer: {int(offer['amount']) / 1e6:.2f} USDC on {offer['network']} -> payTo={offer['payTo']}")
        print("Step 2 -> Bazaar Discovery Schema Present:", "bazaar" in (challenge.get("extensions") or {}))

    if not args.pay or args.probe_only:
        print("\nDry-run complete ($0.00 spent). Pass --pay with EVM_PRIVATE_KEY to settle live on Base.")
        return 0

    pk = os.environ.get("EVM_PRIVATE_KEY", "").strip()
    if not pk:
        print("ERROR: EVM_PRIVATE_KEY is required for --pay.", file=sys.stderr)
        return 1

    sig_hdr = sign_eip3009_v2(pk, challenge)
    post_req = urllib.request.Request(
        args.url,
        data=json.dumps(DEFAULT_PAYLOAD).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "PAYMENT-SIGNATURE": sig_hdr,
            "User-Agent": "CalligraphyPythonX402Demo/2.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(post_req, timeout=30) as resp:
        out = json.loads(resp.read().decode("utf-8"))
        pr = resp.headers.get("payment-response", "")
        print("Step 3 -> HTTP", resp.status, "| PAYMENT-RESPONSE header:", bool(pr))
        print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
