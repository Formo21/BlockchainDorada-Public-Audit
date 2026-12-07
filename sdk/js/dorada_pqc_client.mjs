/**
 * BlockchainDorada + Casco-PQC v3.0 Web3 & Audit JS/TS Client SDK (ESM)
 * Zero external dependencies (uses native fetch).
 */
export class DoradaPQCClient {
  constructor(baseUrl = "https://blockchaindorada.onrender.com") {
    this.baseUrl = baseUrl.replace(/\/+$/, "");
  }

  async _get(path) {
    const res = await fetch(`${this.baseUrl}${path}`);
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }

  async _post(path, body) {
    const res = await fetch(`${this.baseUrl}${path}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }

  // Health, Spec & ZK Audit
  health() { return this._get("/health"); }
  spec() { return this._get("/api/v1/spec"); }
  auditFull(params = {}) { return this._post("/api/v1/audit/full", params); }
  verifyCert(cert, keys) { return this._post("/api/v1/pqc/verify-cert", { cert, keys }); }
  vmExecute(params) { return this._post("/api/v1/vm/execute", params); }
  oracleAttest(params) { return this._post("/api/v1/oracle/attest", params); }
  bridgeMigrate(params) { return this._post("/api/v1/bridge/migrate", params); }

  // Web3 Persistent Testnet (DoradaStore + Supabase)
  faucet(address, amount_pt20 = 10000) { return this._post("/api/v1/testnet/faucet", { address, amount_pt20 }); }
  transferPt20(sender, receiver, amount_pt20, memo = "", nonce = null, signature_hex = null) {
    const body = { sender, receiver, amount_pt20, memo };
    if (nonce !== null) body.nonce = nonce;
    if (signature_hex !== null) body.signature_hex = signature_hex;
    return this._post("/api/v1/testnet/tx", body);
  }
  registerWallet(address, pubkey_hex, pop_signature_hex) {
    return this._post("/api/v1/testnet/wallet/register", { address, pubkey_hex, pop_signature_hex });
  }
  getWallet(address) { return this._get(`/api/v1/testnet/wallet/${encodeURIComponent(address)}`); }
  getState(address) { return this._get(`/api/v1/testnet/state/${encodeURIComponent(address)}`); }
  listBlocks(limit = 20) { return this._get(`/api/v1/testnet/blocks?limit=${limit}`); }
  testnetVmExecute(params) { return this._post("/api/v1/testnet/vm/execute", params); }
  putBlob(content_text, key_label = "default-testnet-blob-key") { return this._post("/api/v1/testnet/blob", { content_text, key_label }); }
  getBlob(blob_id, key_label = "default-testnet-blob-key") { return this._get(`/api/v1/testnet/blob/${encodeURIComponent(blob_id)}?key_label=${encodeURIComponent(key_label)}`); }

  // Homeostatic Economy, PT-20 Factory, Clearing, T-NFT, PoR, Governance & P2P
  getTreasury() { return this._get("/api/v1/testnet/treasury"); }
  createToken(symbol, name, creator_address, max_supply, initial_mint = 0) {
    return this._post("/api/v1/testnet/tokens/create", { symbol, name, creator_address, max_supply, initial_mint });
  }
  transferToken(token_id, sender, receiver, amount) {
    return this._post("/api/v1/testnet/tokens/transfer", { token_id, sender, receiver, amount });
  }
  getTokenBalance(token_id, address) {
    return this._get(`/api/v1/testnet/tokens/${encodeURIComponent(token_id)}/balance/${encodeURIComponent(address)}`);
  }
  clearingBatch(obligations, settle_on_chain = false) {
    return this._post("/api/v1/testnet/clearing/batch", { obligations, settle_on_chain });
  }
  mintTnft(token_id, owner_address, creator_address, royalty_bps = 500, metadata = {}, blob_id = null) {
    return this._post("/api/v1/testnet/tnft/mint", { token_id, owner_address, creator_address, royalty_bps, metadata, blob_id });
  }
  transferTnft(token_id, current_owner, new_owner, sale_price_pt20 = 0) {
    return this._post("/api/v1/testnet/tnft/transfer", { token_id, current_owner, new_owner, sale_price_pt20 });
  }
  getTnft(token_id) { return this._get(`/api/v1/testnet/tnft/${encodeURIComponent(token_id)}`); }
  minePropose(validator_id, q_scaled = 10278, reynolds = 12, turbulent_fee_in = 0) {
    return this._post("/api/v1/testnet/mine/propose", { validator_id, q_scaled, reynolds, turbulent_fee_in });
  }
  getValidator(validator_id) { return this._get(`/api/v1/testnet/validators/${encodeURIComponent(validator_id)}`); }
  proposeDip(dip_id, title, proposer_address, predicted_reynolds = 12, lean4_verified = false) {
    return this._post("/api/v1/testnet/governance/dip/propose", { dip_id, title, proposer_address, predicted_reynolds, lean4_verified });
  }
  voteDip(dip_id, voter_address, support = true, votes = 1) {
    return this._post("/api/v1/testnet/governance/dip/vote", { dip_id, voter_address, support, votes });
  }
  listDips() { return this._get("/api/v1/testnet/governance/dips"); }
  p2pConsensusRound(block_hash_phi256, validator_ids, q_scaled = 10278, reynolds = 12) {
    return this._post("/api/v1/testnet/p2p/consensus-round", { block_hash_phi256, validator_ids, q_scaled, reynolds });
  }
  submitPorEvidence(params) { return this._post("/api/v1/testnet/por/submit-evidence", params); }
  challengePor(validator_id, challenge_passed, slash_penalty = 2000) {
    return this._post("/api/v1/testnet/por/challenge", { validator_id, challenge_passed, slash_penalty });
  }
  ammBatchAuction(orders, reserve_a = 1000000, reserve_b = 2000000) {
    return this._post("/api/v1/testnet/amm/batch-auction", { reserve_a, reserve_b, orders });
  }
  claimUbc(address, agent_class = "human") {
    return this._post("/api/v1/testnet/ubc/claim", { address, agent_class });
  }
  getUbcQuota(address) { return this._get(`/api/v1/testnet/ubc/quota/${encodeURIComponent(address)}`); }
}
