#!/usr/bin/env python3
"""
BlockchainDorada + Casco-PQC v3.0 Web3 & Audit Python Client SDK
================================================================
Zero external dependencies (uses Python stdlib urllib).
Works against https://blockchaindorada.onrender.com or local dorada_api_server.py.
Supports: ZK Audit, DoradaVM, PT-20 Tokens, T-NFTs, Clearing, PoR Mining,
Quadratic Governance (DIPs), Layer 3 Blobs, and Multi-Node BFT-PoR Consensus.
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

    # --- Health, Spec & ZK Audit ---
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
        return self._post("/api/v1/audit/full", {
            "payload_text": payload_text,
            "module_lwe_k": module_lwe_k,
            "merkle_height": merkle_height,
            "avalanche_trials": avalanche_trials,
            "bridge_source_chain": bridge_source_chain,
            **kwargs,
        })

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

    # --- Web3 Persistent Testnet (DoradaStore + Supabase) ---
    def faucet(self, address: str, amount_pt20: int = 10_000) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/faucet", {"address": address, "amount_pt20": amount_pt20})

    @staticmethod
    def canonical_bytes(payload: Dict[str, Any]) -> bytes:
        """Exact canonical UTF-8 JSON bytes signed by register_wallet / transfer_pt20 / transfer_tnft / vote_dip."""
        return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

    def canonical_message(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/wallet/canonical-message", {"payload": payload})

    def transfer_pt20(self, sender: str, receiver: str, amount_pt20: int, memo: str = "", nonce: Optional[int] = None, signature_hex: Optional[str] = None, ml_dsa_87_sig_hex: Optional[str] = None) -> Dict[str, Any]:
        body: Dict[str, Any] = {"sender": sender, "receiver": receiver, "amount_pt20": amount_pt20, "memo": memo}
        if nonce is not None:
            body["nonce"] = nonce
        if signature_hex is not None:
            body["signature_hex"] = signature_hex
        if ml_dsa_87_sig_hex is not None:
            body["ml_dsa_87_sig_hex"] = ml_dsa_87_sig_hex
        return self._post("/api/v1/testnet/tx", body)

    def register_wallet(self, address: str, pubkey_hex: str, pop_signature_hex: str, scheme: str = "ed25519-pop", ml_dsa_87_pk_hex: Optional[str] = None, ml_dsa_87_sig_hex: Optional[str] = None) -> Dict[str, Any]:
        body: Dict[str, Any] = {
            "address": address,
            "pubkey_hex": pubkey_hex,
            "pop_signature_hex": pop_signature_hex,
            "scheme": scheme,
        }
        if ml_dsa_87_pk_hex is not None:
            body["ml_dsa_87_pk_hex"] = ml_dsa_87_pk_hex
        if ml_dsa_87_sig_hex is not None:
            body["ml_dsa_87_sig_hex"] = ml_dsa_87_sig_hex
        return self._post("/api/v1/testnet/wallet/register", body)

    def get_wallet(self, address: str) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/wallet/{address}")

    def get_state(self, address: str) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/state/{address}")

    def list_blocks(self, limit: int = 20) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/blocks?limit={limit}")

    def testnet_vm_execute(self, contract_id: str, bytecode: Optional[List[Tuple[str, Any]]] = None, default_storage: Optional[Dict[str, int]] = None, args: Optional[Dict[str, int]] = None, simulate_reentrancy: bool = False) -> Dict[str, Any]:
        body: Dict[str, Any] = {"contract_id": contract_id, "simulate_reentrancy": simulate_reentrancy}
        if bytecode is not None:
            body["bytecode"] = bytecode
        if default_storage is not None:
            body["default_storage"] = default_storage
        if args is not None:
            body["args"] = args
        return self._post("/api/v1/testnet/vm/execute", body)

    def put_blob(self, content_text: str, key_label: str = "default-testnet-blob-key") -> Dict[str, Any]:
        return self._post("/api/v1/testnet/blob", {"content_text": content_text, "key_label": key_label})

    def get_blob(self, blob_id: str, key_label: str = "default-testnet-blob-key") -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/blob/{blob_id}?key_label={key_label}")

    # --- Homeostatic Economy, PT-20 Factory, Clearing, T-NFT, PoR, Governance & P2P ---
    def get_treasury(self) -> Dict[str, Any]:
        return self._get("/api/v1/testnet/treasury")

    def create_token(self, symbol: str, name: str, creator_address: str, max_supply: int, initial_mint: int = 0) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/tokens/create", {
            "symbol": symbol,
            "name": name,
            "creator_address": creator_address,
            "max_supply": max_supply,
            "initial_mint": initial_mint,
        })

    def transfer_token(self, token_id: str, sender: str, receiver: str, amount: int) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/tokens/transfer", {
            "token_id": token_id,
            "sender": sender,
            "receiver": receiver,
            "amount": amount,
        })

    def get_token_balance(self, token_id: str, address: str) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/tokens/{token_id}/balance/{address}")

    def clearing_batch(self, obligations: List[Dict[str, Any]], settle_on_chain: bool = False) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/clearing/batch", {
            "obligations": obligations,
            "settle_on_chain": settle_on_chain,
        })

    def mint_tnft(self, token_id: str, owner_address: str, creator_address: str, royalty_bps: int = 500, metadata: Optional[Dict[str, Any]] = None, blob_id: Optional[str] = None) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/tnft/mint", {
            "token_id": token_id,
            "owner_address": owner_address,
            "creator_address": creator_address,
            "royalty_bps": royalty_bps,
            "metadata": metadata or {},
            "blob_id": blob_id,
        })

    def transfer_tnft(self, token_id: str, current_owner: str, new_owner: str, sale_price_pt20: int = 0) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/tnft/transfer", {
            "token_id": token_id,
            "current_owner": current_owner,
            "new_owner": new_owner,
            "sale_price_pt20": sale_price_pt20,
        })

    def get_tnft(self, token_id: str) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/tnft/{token_id}")

    def mine_propose(self, validator_id: str, q_scaled: int = 10278, reynolds: int = 12, turbulent_fee_in: int = 0) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/mine/propose", {
            "validator_id": validator_id,
            "q_scaled": q_scaled,
            "reynolds": reynolds,
            "turbulent_fee_in": turbulent_fee_in,
        })

    def get_validator(self, validator_id: str) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/validators/{validator_id}")

    def propose_dip(self, dip_id: str, title: str, proposer_address: str, predicted_reynolds: int = 12, lean4_verified: bool = False) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/governance/dip/propose", {
            "dip_id": dip_id,
            "title": title,
            "proposer_address": proposer_address,
            "predicted_reynolds": predicted_reynolds,
            "lean4_verified": lean4_verified,
        })

    def vote_dip(self, dip_id: str, voter_address: str, support: bool = True, votes: int = 1) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/governance/dip/vote", {
            "dip_id": dip_id,
            "voter_address": voter_address,
            "support": support,
            "votes": votes,
        })

    def list_dips(self) -> Dict[str, Any]:
        return self._get("/api/v1/testnet/governance/dips")

    def p2p_consensus_round(self, block_hash_phi256: str, validator_ids: List[str], q_scaled: int = 10278, reynolds: int = 12) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/p2p/consensus-round", {
            "block_hash_phi256": block_hash_phi256,
            "validator_ids": validator_ids,
            "q_scaled": q_scaled,
            "reynolds": reynolds,
        })

    # --- PoR 2.0, Anti-MEV Batch Auction & Universal Basic Compute (UBC) ---
    def submit_por_evidence(self, validator_id: str, tip_block_hash: str, work_type: str = "ker_d_clearing", proof_digest_phi256: str = "", q_work: int = 9500, q_up: int = 9500, q_loc: int = 9000, q_hw: int = 8500, q_pred: int = 9000) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/por/submit-evidence", {
            "validator_id": validator_id,
            "tip_block_hash": tip_block_hash,
            "work_type": work_type,
            "proof_digest_phi256": proof_digest_phi256 or ("a" * 32),
            "q_work": q_work, "q_up": q_up, "q_loc": q_loc, "q_hw": q_hw, "q_pred": q_pred,
        })

    def challenge_por(self, validator_id: str, challenge_passed: bool, slash_penalty: int = 2000) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/por/challenge", {
            "validator_id": validator_id,
            "challenge_passed": challenge_passed,
            "slash_penalty": slash_penalty,
        })

    def amm_batch_auction(self, orders: List[Dict[str, Any]], reserve_a: int = 1_000_000, reserve_b: int = 2_000_000) -> Dict[str, Any]:
        return self._post("/api/v1/testnet/amm/batch-auction", {
            "reserve_a": reserve_a,
            "reserve_b": reserve_b,
            "orders": orders,
        })

    def claim_ubc(self, address: str, agent_class: str = "human") -> Dict[str, Any]:
        return self._post("/api/v1/testnet/ubc/claim", {"address": address, "agent_class": agent_class})

    def get_ubc_quota(self, address: str) -> Dict[str, Any]:
        return self._get(f"/api/v1/testnet/ubc/quota/{address}")
