#!/usr/bin/env python3
"""
Standalone Zero-Knowledge Black-Box Audit Runner for BlockchainDorada + Casco-PQC v3.0
=======================================================================================
License: MIT
Runs against https://blockchaindorada.onrender.com (or a custom --url) using
fresh auditor-generated nonces and payloads.
"""

from __future__ import annotations

import argparse
import os
import secrets
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "sdk", "python"))

from dorada_pqc_client import DoradaPQCClient  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description="Run Zero-Knowledge Black-Box Audit on BlockchainDorada")
    parser.add_argument("--url", default="https://blockchaindorada.onrender.com", help="Target harness base URL")
    args = parser.parse_args()

    client = DoradaPQCClient(args.url)
    print(f"Auditing target: {args.url}")

    health = client.health()
    print("1. /health:", health)
    assert health["status"] == "ok"
    assert health["native_ct_rust"] is True
    assert health["nist_cnsa2_enabled"] is True

    spec = client.spec()
    print("2. /api/v1/spec:", spec["protocol"])

    for k, chain, addr in (
        (4, "bitcoin", "bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh"),
        (3, "solana", "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU"),
    ):
        nonce = secrets.token_hex(32)
        res = client.audit_full(
            payload_text=f"Independent Audit k={k} chain={chain}",
            challenge_nonce_hex=nonce,
            module_lwe_k=k,
            merkle_height=2,
            avalanche_trials=16,
            bridge_source_chain=chain,
            bridge_source_address=addr,
        )
        assert res["verdict"] == "VERIFIED_FULL_BLACKBOX", res
        bundle = res["public_verification_bundle"]
        cert_ok = client.verify_cert(bundle["signed_claim"], {bundle["key_id"]: bundle["public_key_b64"]})
        assert cert_ok["valid"] is True
        print(f"3. /api/v1/audit/full (k={k}, {chain}): {res['verdict']} | dim={res['module_lwe_dimension']} | cert_valid=True")

    print("\nALL PUBLIC ZERO-KNOWLEDGE AUDIT CHECKS PASSED!")


if __name__ == "__main__":
    main()
