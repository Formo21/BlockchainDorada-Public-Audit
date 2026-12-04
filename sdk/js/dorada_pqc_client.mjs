/**
 * BlockchainDorada + Casco-PQC v3.0 Lightweight JS/TS Client SDK (ESM)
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

  health() { return this._get("/health"); }
  spec() { return this._get("/api/v1/spec"); }
  auditFull(params = {}) { return this._post("/api/v1/audit/full", params); }
  verifyCert(cert, keys) { return this._post("/api/v1/pqc/verify-cert", { cert, keys }); }
  vmExecute(params) { return this._post("/api/v1/vm/execute", params); }
  oracleAttest(params) { return this._post("/api/v1/oracle/attest", params); }
  bridgeMigrate(params) { return this._post("/api/v1/bridge/migrate", params); }
}
