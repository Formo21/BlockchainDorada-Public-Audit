# BlockchainDorada + Casco-PQC v3.0 — Public Audit & SDK Repository

> **Lead Author & Primary Inventor:** **Gabriel Oscar Casco** `<omegavirtualmachine@gmail.com>`  
> *Independent Scientific Researcher, Formosa, Argentina*

This is the **public, IP-safe audit repository** for **BlockchainDorada** and **Casco-PQC v3.0 (CNSA 2.0 Hybrid)**.  
Proprietary internal implementations (PPU silicon RTL, internal `RNGR-F` topologies, and magic constants) remain in the private core repository; this repository exposes everything required for transparent external verification:

* **Live Zero-Knowledge Audit Harness & Web3 Explorer:** [`https://blockchaindorada.onrender.com/explorer`](https://blockchaindorada.onrender.com/explorer) ([Swagger `/docs`](https://blockchaindorada.onrender.com/docs) | [`/openapi.json`](https://blockchaindorada.onrender.com/openapi.json))
* **Public Tokenomics & Clearing Spec:** [`docs/PUBLIC_TOKENOMICS_AND_CLEARING_SPEC.md`](docs/PUBLIC_TOKENOMICS_AND_CLEARING_SPEC.md)
* **FIPS 140-3 Module Boundary Spec:** [`docs/FIPS_140_3_MODULE_BOUNDARY_SPEC.md`](docs/FIPS_140_3_MODULE_BOUNDARY_SPEC.md)
* **OpenAPI 3.1.0 Contract:** [`openapi.json`](openapi.json)
* **Security Claims & Threat Model:** [`docs/SECURITY_CLAIMS_AND_REDUCTIONS.md`](docs/SECURITY_CLAIMS_AND_REDUCTIONS.md)
* **Universal Audit Playbook (Humans & AI Agents):** [`docs/UNIVERSAL_ZK_AUDIT_PLAYBOOK.md`](docs/UNIVERSAL_ZK_AUDIT_PLAYBOOK.md)
* **API Guide:** [`docs/API_HARNESS_AND_OPENAPI_GUIDE.md`](docs/API_HARNESS_AND_OPENAPI_GUIDE.md)
* **Live Audit Report (Grok xAI, 2026-12-03):** [`docs/GROK_LIVE_ZK_AUDIT_REPORT_2026_12_03.md`](docs/GROK_LIVE_ZK_AUDIT_REPORT_2026_12_03.md)
* **Client SDKs:** [`sdk/python/dorada_pqc_client.py`](sdk/python/dorada_pqc_client.py) & [`sdk/js/dorada_pqc_client.mjs`](sdk/js/dorada_pqc_client.mjs)
* **Lean 4 Formal Invariants:** [`lean4/PostQuantumInvariants.lean`](lean4/PostQuantumInvariants.lean) & [`lean4/BlockchainDoradaInvariants.lean`](lean4/BlockchainDoradaInvariants.lean)

---

## Official Zenodo DOIs (v2.0.0)
* **Package 1 (Whitepaper, Public Tokenomics & Spec):** [`10.5281/zenodo.24894849`](https://doi.org/10.5281/zenodo.24894849) (Concept DOI: `10.5281/zenodo.24834167`)
* **Package 2 (Lean 4 Formal Verification — 14 Theorems):** [`10.5281/zenodo.24894868`](https://doi.org/10.5281/zenodo.24894868) (Concept DOI: `10.5281/zenodo.24834176`)
* **Package 3 (ZK Audit Harness, 38+ Endpoint OpenAPI & SDKs):** [`10.5281/zenodo.24894881`](https://doi.org/10.5281/zenodo.24894881) (Concept DOI: `10.5281/zenodo.24834184`)
* **Package 4 (Formal Economics Paper, Lean 4 Theorems XI–XVI, Cluster & Kaggle 3,279-Invoice Benchmarks):** [`10.5281/zenodo.24953612`](https://doi.org/10.5281/zenodo.24953612) (Concept DOI: `10.5281/zenodo.24945432`)

---

## 1-Command Live Audit

```bash
python audit_runner.py --url https://blockchaindorada.onrender.com
```

---

## Licensing
* **Code, SDKs, Audit Runner & Lean 4 Proofs:** MIT License ([`LICENSE`](LICENSE)).
* **Documentation & Specifications (`docs/`):** Creative Commons Attribution 4.0 International (**CC-BY-4.0**).
