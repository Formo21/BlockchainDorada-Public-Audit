# BlockchainDorada + Casco-PQC v3.0: Guía Pública de API REST, OpenAPI y Arnés de Auditoría Zero-Knowledge

> **Autor e Inventor Principal:** **Gabriel Oscar Casco** `<omegavirtualmachine@gmail.com>`  
> *Independent Scientific Researcher, Formosa, Argentina*

Esta guía documenta todos los endpoints públicos de **`dorada_api_server.py`**, diseñados para que **humanos e Inteligencias Artificiales** puedan auditar el ecosistema completo en modalidad **Zero-Knowledge (caja negra)** inyectando sus propios inputs y configuraciones, sin exposición de propiedad intelectual privada.

* **Documentación interactiva Swagger UI:** `/docs`
* **Documentación ReDoc:** `/redoc`
* **Esquema OpenAPI 3.1.0 (online y offline):** `/openapi.json` y [`openapi.json`](../openapi.json)

---

## 1. Endpoints de Salud y Especificación

### `GET /` y `GET /health`
Verifica que el servicio esté activo y confirma si el núcleo nativo Rust en tiempo constante (`native_ct_rust`) y las primitivas NIST CNSA 2.0 (`nist_cnsa2_enabled`) están activas.

### `GET /api/v1/spec`
Devuelve la especificación pública de todos los subsistemas activos y la política de protección de IP.

### `GET /api/v1/docs/guide`, `/api/v1/docs/security-claims`, `/api/v1/docs/audit-playbook`, `/api/v1/docs/examples`
Sirven directamente por HTTP la documentación pública en Markdown (guía de API, reducciones de seguridad, playbook de auditoría) y ejemplos listos para copiar en `curl`, Python SDK y JS SDK. *(Nota: las fórmulas y constantes internas permanecen fuera de los endpoints públicos para proteger la propiedad intelectual).*

---

## 2. Arnés de Auditoría Completa Zero-Knowledge

### `POST /api/v1/audit/full`
**Para qué sirve:** Ejecuta una auditoría integral *end-to-end* de **todas** las capas (`PHI256-v2` SAC, `ML-KEM-1024 + PLLE-v12 + RNGR-F`, `AEAD` + rechazo de *tampering*, firma triple `casco-pqc-cnsa2-v3`, `PT-20` + Zeckendorf, `PhaseLockAMMPQC`, `TopologicalNFTPQC`, `DoradaVM` + *rollback* anti-reentrancia, `TruthStakingOracle`, y `CrossChainPQCBridge`) con **tus propios inputs y configuraciones**.

**Parámetros configurables principales:**
* `payload_text` / `payload_hex`: tu dato arbitrario de prueba.
* `challenge_nonce_hex`: tu *nonce* criptográfico ($\ge 16$ bytes).
* `module_lwe_k`: rango de Module-LWE (`1`, `2`, `3`=768-D, `4`=1024-D).
* `merkle_height`: altura del árbol `Merkle-WOTS+` (`1..6`).
* `avalanche_trials` (`1..64`) y `tamper_bit_index` (`0..255`).
* Parámetros de negocio: `pt20_mint_amount`, `pt20_transfer_amount`, `amm_reserve_a/b`, `amm_swap_in`, `oracle_f_exp/m_c/reynolds/i_mod`, `bridge_source_chain` (`bitcoin` | `ethereum` | `solana`).

```bash
curl -s -X POST http://localhost:8080/api/v1/audit/full \
  -H "Content-Type: application/json" \
  -d '{
    "payload_text": "Auditoría externa independiente 2026",
    "module_lwe_k": 4,
    "merkle_height": 2,
    "avalanche_trials": 32,
    "tamper_bit_index": 7,
    "bridge_source_chain": "solana",
    "bridge_source_address": "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU"
  }' | jq
```

### `POST /api/v1/pqc/verify-cert`
**Para qué sirve:** Verificador *stateless* independiente para certificados `casco-pqc-cnsa2-v3`, `v2`, `v1` y `ed25519`. Permite comprobar el `public_verification_bundle` devuelto por `/api/v1/audit/full` (o probar que cualquier mutación devuelve `"valid": false`).

---

## 3. Endpoints Modulares (Pruebas Aisladas por Subsistema)

| Endpoint | Para qué sirve | Inputs/Configuraciones que puedes inyectar |
| :--- | :--- | :--- |
| **`POST /api/v1/tx/simulate`** | Simula emisión `PT-20`, transferencia exacta, codificación Zeckendorf libre de `'11'`, minado de bloque OSVC y prueba de *tampering*. | `mint_amount`, `transfer_amount`, `memo`, `tamper_test` |
| **`POST /api/v1/vm/execute`** | Despliega y ejecuta bytecode personalizado en `DoradaVM` (con opción de simular ataque reentrante para verificar *rollback* atómico). | `contract_id`, `bytecode`, `initial_storage`, `args`, `max_steps`, `max_call_depth`, `simulate_reentrancy` |
| **`POST /api/v1/oracle/attest`** | Evalúa un enunciado físico/telemetría por $Q$-Factor en enteros escalados y lo firma con `casco-pqc-cnsa2-v3`. | `claim_id`, `statement_text`, `f_exp`, `m_c`, `reynolds`, `i_mod`, `use_cnsa2` |
| **`POST /api/v1/amm/quote-swap`** | Simula un intercambio exacto en enteros en `PhaseLockAMMPQC`. | `reserve_a`, `reserve_b`, `amount_in_a` |
| **`POST /api/v1/tnft/seal`** | Sella un `TopologicalNFTPQC` en $\mathbb{F}_{2^{61}-1}$ ($L_k = Wr + Tw$) y verifica rechazo ante alteración. | `token_id`, `content_text`, `tamper_test` |
| **`POST /api/v1/escrow/roundtrip`** | Bloquea un secreto con `PQCZeroEscrow` (`PLLE-v12` + `RNGR-F` + `AEAD`), lo desbloquea con el receptor autorizado y verifica el bloqueo al intruso. | `secret_asset_text`, `module_lwe_k` (`1..4`) |
| **`POST /api/v1/bridge/migrate`** | Emite un recibo de custodia PQC (`ML-DSA-87 + SLH-PHI256`) para migrar desde cadenas ECC deprecadas (`bitcoin`, `ethereum`, `solana`) hacia `BlockchainDorada`. | `source_chain`, `source_address`, `target_dorada_address`, `amount_units` |
| **`POST /api/v1/testnet/faucet`** | Emite tokens `PT-20` en la Testnet persistente (`DoradaStore` Capa 1: Supabase PostgreSQL / SQLite WAL). | `address`, `amount_pt20` |
| **`POST /api/v1/testnet/tx`** | Ejecuta una transferencia `PT-20` persistente y sella el bloque con `F_p` Călugăreanu-Moffatt. | `sender`, `receiver`, `amount_pt20`, `memo` |
| **`GET /api/v1/testnet/state/{address}`** y **`GET /api/v1/testnet/blocks`** | Consulta saldo/nonce y lista bloques persistidos en `DoradaStore`. | `address`, `limit` |
| **`POST /api/v1/testnet/vm/execute`** | Ejecuta `DoradaVM` con *snapshots* atómicos persistentes en disco (`DoradaStore` Capa 2) y *rollback* anti-reentrancia. | `contract_id`, `bytecode`, `default_storage`, `args`, `simulate_reentrancy` |
| **`POST /api/v1/testnet/blob`** y **`GET /api/v1/testnet/blob/{blob_id}`** | Guarda y recupera blobs en *chunks* de Fibonacci cifrados con `AEAD` y sello topológico $\mathbb{F}_{2^{61}-1}$ (`DoradaStore` Capa 3). | `content_text`, `key_label`, `blob_id` |
| **`GET /api/v1/testnet/treasury`** | Consulta el estado del Equilibrio Homeostático de Dos Reservorios ($S_t + R_t = S_{\max}$). | — |
| **`POST /api/v1/testnet/tokens/create`**, **`/transfer`**, **`GET .../balance/{address}`** | Fábrica de tokens `PT-20` emitidos por usuarios, transferencias y consulta de saldos. | `symbol`, `name`, `creator_address`, `max_supply`, `initial_mint` |
| **`POST /api/v1/testnet/clearing/batch`** | Ejecuta *clearing* multilateral en $\ker(D) \subset \mathbb{Z}$ para desbloquear *gridlock* bancario/B2B preservando posiciones netas. | `obligations`, `settle_on_chain` |
| **`POST /api/v1/testnet/tnft/mint`**, **`/transfer`**, **`GET /api/v1/testnet/tnft/{token_id}`** | Emite y transfiere `T-NFTs` persistentes con regalías automáticas en protocolo (`royalty_bps`). | `token_id`, `owner_address`, `creator_address`, `royalty_bps`, `sale_price_pt20` |
| **`POST /api/v1/testnet/mine/propose`** y **`GET /api/v1/testnet/validators/{validator_id}`** | Propone bloques laminares *Proof of Resonance* ($Q \ge 80.0$, $Re < 1000$) y consulta reputación de Acordes Primos. | `validator_id`, `q_scaled`, `q_factor`, `reynolds`, `turbulent_fee_in` |
| **`POST /api/v1/testnet/por/submit-evidence`** y **`/por/challenge`** | Envía evidencia verificable de trabajo útil (`PoR 2.0`) y evalúa *challenges* con *slashing* automático. | `validator_id`, `tip_block_hash`, `q_work..q_pred`, `challenge_passed` |
| **`POST /api/v1/testnet/amm/batch-auction`** | Subasta por lotes *Anti-MEV* a precio uniforme con `fills` ordenados canónicamente. | `reserve_a`, `reserve_b`, `orders` |
| **`POST /api/v1/testnet/ubc/claim`** y **`GET /api/v1/testnet/ubc/quota/{address}`** | Cuotas no inflacionarias de capacidad (*UBC*) diferenciadas por clase (`human` vs `ai_agent`). | `address`, `agent_class` |
| **`POST /api/v1/audit/economy-stress`** | Simulador reproducible de estrés económico (hasta `5000` épocas, *clearing* $\ker(D)$ y *batch* anti-MEV). | `s_max`, `epochs`, `turbulent_fee_per_epoch`, `clearing_cycles` |
| **`GET /api/v1/empirical/bcra-argentina`**, **`/presupuesto-argentina`**, **`/kaggle-sme-clearing`** | Conexión en vivo (`10/min/IP`, caché `60s`) a BCRA v4.0, Presupuesto Abierto Argentina y benchmark sobre 3,279 facturas reales (Kaggle). | `ejercicio` (opcional en Presupuesto) |
| **`GET /api/v1/docs/constitution`**, **`/economic-paper`**, **`/manifesto`** | Documentos públicos IP-safe de la Constitución Monetaria, Paper Económico (`10.5281/zenodo.24945433`) y Manifiesto. | — |

---

## 4. Despliegue en Render (1-Clic Blueprint / Docker)

El repositorio incluye [`Dockerfile`](../Dockerfile) y [`render.yaml`](../render.yaml):
1. En Render, selecciona **New + $\to$ Blueprint** (o **Web Service $\to$ Docker**) apuntando a `https://github.com/Formo21/BlockchainDorada`.
2. Render compilará automáticamente `libcasco_pqc_ct.so` en Rust y expondrá la API + `/docs` + `/openapi.json` en HTTPS.
