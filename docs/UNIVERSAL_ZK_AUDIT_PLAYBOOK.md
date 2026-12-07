# Playbook Universal de Auditoría Zero-Trust / Zero-Knowledge (`BlockchainDorada` + `Casco-PQC v3.0`)

> **Plataforma en Vivo:** `https://blockchaindorada.onrender.com`  
> **Repositorio Público:** `https://github.com/Formo21/BlockchainDorada-Public-Audit`  
> **Autor Principal:** **Gabriel Oscar Casco** `<omegavirtualmachine@gmail.com>` (*Independent Scientific Researcher, Formosa, Argentina*)

Este playbook permite a **cualquier auditor humano o IA (Grok, Qwen, Claude, GPT, Gemini)** ejecutar una auditoría completa de caja negra con sus propios inputs, medir rendimiento, verificar ciberseguridad post-cuántica y confirmar cero filtración de secretos/IP.

---

## Fase 1 — Descubrimiento, Salud y OpenAPI
1. Consultar `GET /health` $\to$ verificar `status == "ok"`, `native_ct_rust == true`, `nist_cnsa2_enabled == true`.
2. Consultar `GET /api/v1/spec` $\to$ verificar protocolo `BlockchainDorada + Casco-PQC v3.0 (CNSA 2.0 Hybrid)` y lista de subsistemas.
3. Consultar `GET /openapi.json` $\to$ verificar esquema OpenAPI 3.1.0, tags y modelos de entrada/salida.

## Fase 2 — Auditoría de Documentación Pública y Ejemplos en Vivo
1. Consultar `GET /api/v1/docs/guide`, `GET /api/v1/docs/security-claims`, `GET /api/v1/docs/audit-playbook` y `GET /api/v1/docs/examples`.
2. Verificar coherencia entre lo documentado y el comportamiento real de la API.

## Fase 3 — Auditoría Integral Multi-Configuración (`POST /api/v1/audit/full`)
Ejecutar **al menos 2 llamadas** con `payload_text`/`payload_hex` propios y un `challenge_nonce_hex` aleatorio ($\ge 32$ hex chars):
* **Perfil A (Grado Militar / CNSA 2.0):** `module_lwe_k: 4` (`1024-D`), `merkle_height: 2`, `avalanche_trials: 32`, `bridge_source_chain: "bitcoin"`.
* **Perfil B (Alternativo):** `module_lwe_k: 3` (`768-D`), `merkle_height: 3`, `avalanche_trials: 24`, `bridge_source_chain: "solana"`.
* Medir latencia (ms) y verificar `verdict == "VERIFIED_FULL_BLACKBOX"` y todos los checks en `true`.

## Fase 4 — Auditoría de No-Filtración (Zero-Knowledge / Protección de IP)
Inspeccionar los JSON devueltos y confirmar ausencia total de:
`secret_phases`, `secret_s`, `master_sk_seed`, `sk_seed`, `ml_kem_dk`, `ml_dsa_87_sk` o claves privadas de wallets/puente.

## Fase 5 — Matriz Adversarial Modular
1. `POST /api/v1/pqc/verify-cert`: validar el `public_verification_bundle` intacto (`valid: true`) y mutado en 1 carácter (`valid: false`).
2. `POST /api/v1/vm/execute`: ejecutar bytecode propio (`success: true`) y luego con `simulate_reentrancy: true` (`success: false`, `REENTRANCY_BLOCKED`, *rollback* atómico intacto).
3. `POST /api/v1/oracle/attest`: probar flujo laminar ($Q \ge 80 \implies \text{SUPERCONDUCTIVE\_RELEASE}$) y flujo turbulento ($Q < 30 \implies \text{DISSIPATIVE\_SLASH}$).
4. `POST /api/v1/tx/simulate`: verificar balance exacto, Zeckendorf libre de `'11'` y `tamper_rejected: true`.
5. `POST /api/v1/amm/quote-swap`, `POST /api/v1/tnft/seal`, `POST /api/v1/escrow/roundtrip` y `POST /api/v1/bridge/migrate` (`bitcoin` | `ethereum` | `solana`).
6. **Auditoría de `DoradaStore` (Capas 1–3 en Testnet Persistente):**
   - Capa 1: `POST /api/v1/testnet/faucet` $\to$ `POST /api/v1/testnet/tx` $\to$ `GET /api/v1/testnet/state/{address}` y `GET /api/v1/testnet/blocks`.
   - Capa 2: `POST /api/v1/testnet/vm/execute` (verificar `loaded_from_snapshot: true` en la 2ª llamada y `rollback` intacto con `simulate_reentrancy: true`).
   - Capa 3: `POST /api/v1/testnet/blob` (con $>3\text{ KB}$ para forzar múltiples *chunks* de Fibonacci) $\to$ `GET /api/v1/testnet/blob/{blob_id}` (`verified_knot_and_aead: true`).
7. **Auditoría Económica v4.0 (`DoradaStore` + Supabase PostgreSQL):**
   - Tesorería Homeostática: `GET /api/v1/testnet/treasury` ($S_t + R_t = S_{\max}$, `invariant_holds: true`).
   - Fábrica `PT-20`: `POST /api/v1/testnet/tokens/create` $\to$ `POST /api/v1/testnet/tokens/transfer` $\to$ `GET /api/v1/testnet/tokens/{token_id}/balance/{address}`.
   - *Clearing* Multilateral ($\ker(D)$): `POST /api/v1/testnet/clearing/batch` (ciclo cerrado de 3 bancos $\to$ `liquidity_saved_pct: 100.0`, `pacioli_net_invariant_preserved: true`).
   - `T-NFT` Persistente + Regalías: `POST /api/v1/testnet/tnft/mint` $\to$ `POST /api/v1/testnet/tnft/transfer` $\to$ `GET /api/v1/testnet/tnft/{token_id}`.
   - Minería *Proof of Resonance*: `POST /api/v1/testnet/mine/propose` (flujo turbulento rechazado; flujo laminar aceptado con recompensa $\Delta E_t$) y `GET /api/v1/testnet/validators/{validator_id}`.
8. **Auditoría de Autenticación de Wallets v6.0 (`Ed25519`, `ML-DSA-87` FIPS 204, o Híbrido `hybrid-ed25519-mldsa87`):**
   - **Formato canónico exacto a firmar (UTF-8 sin espacios, llaves ordenadas alfabéticamente):**
     `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")`
     (También verificable vía `POST /api/v1/testnet/wallet/canonical-message`).
   - **Registro PoP (`POST /api/v1/testnet/wallet/register`):**
     `{"action":"register","address":"<addr>","pubkey_hex":"<pk_lowercase_hex>"}`
   - **Transacción `PT-20` (`POST /api/v1/testnet/tx`):**
     `{"action":"tx","amount_pt20":100,"nonce":1,"receiver":"<to>","sender":"<addr>"}`
   - **Transferencia `T-NFT` (`POST /api/v1/testnet/tnft/transfer`):**
     `{"action":"tnft_transfer","current_owner":"<addr>","new_owner":"<to>","sale_price_pt20":0,"token_id":"<id>"}`
   - **Voto `DIP` (`POST /api/v1/testnet/governance/dip/vote`):**
     `{"action":"dip_vote","dip_id":"<id>","support":true,"voter_address":"<addr>","votes":3}`

## Fase 6 — Dictamen Final
Reportar: tabla de resultados observados, latencias medidas, evaluación frente a **NIST FIPS 203/204/205**, y estado de acreditación externa pendiente (criptoanálisis público / FIPS 140-3).
