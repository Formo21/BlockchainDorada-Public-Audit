# BlockchainDorada + Casco-PQC v3.0 — Public Audit & SDK Repository

> **Lead Author & Primary Inventor:** **Gabriel Oscar Casco** `<omegavirtualmachine@gmail.com>`  
> *Independent Scientific Researcher, Formosa, Argentina*

This is the **public, IP-safe audit repository** for **BlockchainDorada** and **Casco-PQC v3.0 (CNSA 2.0 Hybrid)**.  
Proprietary internal implementations (PPU silicon RTL, internal `RNGR-F` topologies, and magic constants) remain in the private core repository; this repository exposes everything required for transparent external verification:

* **Live Zero-Knowledge Audit Harness:** [`https://blockchaindorada.onrender.com`](https://blockchaindorada.onrender.com) ([Swagger `/docs`](https://blockchaindorada.onrender.com/docs) | [`/openapi.json`](https://blockchaindorada.onrender.com/openapi.json))
* **OpenAPI 3.1.0 Contract:** [`openapi.json`](openapi.json)
* **Security Claims & Threat Model:** [`docs/SECURITY_CLAIMS_AND_REDUCTIONS.md`](docs/SECURITY_CLAIMS_AND_REDUCTIONS.md)
* **Universal Audit Playbook (Humans & AI Agents):** [`docs/UNIVERSAL_ZK_AUDIT_PLAYBOOK.md`](docs/UNIVERSAL_ZK_AUDIT_PLAYBOOK.md)
* **API Guide:** [`docs/API_HARNESS_AND_OPENAPI_GUIDE.md`](docs/API_HARNESS_AND_OPENAPI_GUIDE.md)
* **Live Audit Report (Grok xAI, 2026-12-03):** [`docs/GROK_LIVE_ZK_AUDIT_REPORT_2026_12_03.md`](docs/GROK_LIVE_ZK_AUDIT_REPORT_2026_12_03.md)
* **Client SDKs:** [`sdk/python/dorada_pqc_client.py`](sdk/python/dorada_pqc_client.py) & [`sdk/js/dorada_pqc_client.mjs`](sdk/js/dorada_pqc_client.mjs)
* **Lean 4 Formal Invariants:** [`lean4/PostQuantumInvariants.lean`](lean4/PostQuantumInvariants.lean) & [`lean4/BlockchainDoradaInvariants.lean`](lean4/BlockchainDoradaInvariants.lean)

---

## Official Zenodo DOIs
* **Package 1 (Whitepaper, Security Claims & OpenAPI):** [`10.5281/zenodo.24834168`](https://doi.org/10.5281/zenodo.24834168)
* **Package 2 (Lean 4 Formal Verification):** [`10.5281/zenodo.24834177`](https://doi.org/10.5281/zenodo.24834177)
* **Package 3 (ZK Audit Harness & SDKs):** [`10.5281/zenodo.24834185`](https://doi.org/10.5281/zenodo.24834185)

---

## 1-Command Live Audit

```bash
python audit_runner.py --url https://blockchaindorada.onrender.com
```

---

## Licensing
* **Code, SDKs, Audit Runner & Lean 4 Proofs:** MIT License ([`LICENSE`](LICENSE)).
* **Documentation & Specifications (`docs/`):** Creative Commons Attribution 4.0 International (**CC-BY-4.0**).
