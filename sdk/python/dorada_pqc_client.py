#!/usr/bin/env python3
"""
BlockchainDorada + Casco-PQC v3.0 Lightweight Python Client SDK
===============================================================
Zero external dependencies (uses Python stdlib urllib).
Works against https://blockchaindorada.onrender.com or local dorada_api_server.py.
"""

from __future__ import annotations

import json
import urllib.request
from typing import Any, Dict, List, Optional, Tuple


class DoradaPQCClient:
    def __init__(self, base_url: str = "https://blockchaindorada.onrender.com", timeout: int = 60):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _get(self, path: str) -> Dict[str, Any]:
        with urllib.request.urlopen(f"{self.base_url}{path}", timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def _post(self, path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        req = urllib.request.Request(
            f"{self.base_url}{path}",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def health(self) -> Dict[str, Any]:
        return self._get("/health")

    def spec(self) -> Dict[str, Any]:
        return self._get("/api/v1/spec")

    def audit_full(
        self,
        payload_text: str = "SDK Audit Payload",
        module_lwe_k: int = 4,
        merkle_height: int = 2,
        avalanche_trials: int = 16,
        bridge_source_chain: str = "bitcoin",
        **kwargs: Any,
    ) -> Dict[str, Any]:
        body = {
            "payload_text": payload_text,
            "module_lwe_k": module_lwe_k,
            "merkle_height": merkle_height,
            "avalanche_trials": avalanche_trials,
            "bridge_source_chain": bridge_source_chain,
            **kwargs,
        }
        return self._post("/api/v1/audit/full", body)

    def verify_cert(self, cert: Dict[str, Any], keys: Dict[str, str]) -> Dict[str, Any]:
        return self._post("/api/v1/pqc/verify-cert", {"cert": cert, "keys": keys})

    def vm_execute(
        self,
        contract_id: str,
        bytecode: List[Tuple[str, Any]],
        initial_storage: Optional[Dict[str, int]] = None,
        args: Optional[Dict[str, int]] = None,
        simulate_reentrancy: bool = False,
    ) -> Dict[str, Any]:
        return self._post("/api/v1/vm/execute", {
            "contract_id": contract_id,
            "bytecode": bytecode,
            "initial_storage": initial_storage or {},
            "args": args or {},
            "simulate_reentrancy": simulate_reentrancy,
        })

    def oracle_attest(self, claim_id: str, statement_text: str, f_exp: int, m_c: int, reynolds: int, i_mod: int) -> Dict[str, Any]:
        return self._post("/api/v1/oracle/attest", {
            "claim_id": claim_id,
            "statement_text": statement_text,
            "f_exp": f_exp,
            "m_c": m_c,
            "reynolds": reynolds,
            "i_mod": i_mod,
        })

    def bridge_migrate(self, source_chain: str, source_address: str, amount_units: int) -> Dict[str, Any]:
        return self._post("/api/v1/bridge/migrate", {
            "source_chain": source_chain,
            "source_address": source_address,
            "amount_units": amount_units,
        })
