# Casco-PQC v3.0 & BlockchainDorada: Security Claims, Black-Box Observations & Formal Scope

> **Lead Author:** **Gabriel Oscar Casco** `<omegavirtualmachine@gmail.com>`  
> *Independent Scientific Researcher, Formosa, Argentina*  
> **Documentation License:** CC-BY-4.0

## 1. Explicit Distinction of Evidence Levels

To maintain strict scientific honesty for external cryptanalysts and auditors, we separate our assertions into three categories:

1. **Proven Machine-Checked Invariants (Lean 4 — 13 theorems, `0` errors, `0` `sorry`):**
   * Elementary algebraic, arithmetic, and resource-bounding invariants verified in [`lean4/PostQuantumInvariants.lean`](../lean4/PostQuantumInvariants.lean) and [`lean4/BlockchainDoradaInvariants.lean`](../lean4/BlockchainDoradaInvariants.lean): Shannon OTP involutivity & injectivity, XOR key annihilation, universal Ramanujan spectral gap for all $d \ge 6$, Winternitz checksum anti-forgery monotonicity, $\mathbb{F}_{2^{61}-1}$ and Ring-LWE modulus bounds, PT-20 supply conservation, Călugăreanu modular closure, universal AMM non-draining bound ($dy < r_b$), DoradaVM call-depth bound, and atomic rollback. These do not constitute full cryptographic security reductions.
2. **Design Claims & Standard Composition Arguments (Not Yet Independently Audited):**
   * **KEM Hybrid Combiner:** Under the Random Oracle Model (ROM) for the 256-bit hash combiner, session-key indistinguishability aims to hold if **at least one** of NIST FIPS 203 `ML-KEM-1024` or the proprietary `PLLE-v12` (Module-LWE $k=4, q=3329, n=256$) + `RNGR-F` $\mathbb{F}_{2^{61}-1}$ layer remains unbroken. Full formal IND-CCA2 proof of the combined wrapper is a subject for external peer review.
   * **Triple-Redundant Signature (`casco-pqc-cnsa2-v3`):** Forging requires breaking `Ed25519`, NIST FIPS 204 `ML-DSA-87`, **and** hash-based `Merkle-WOTS+` (`XMSS-PHI256`) simultaneously.
   * **Information-Theoretic Mode:** Single-use Shannon OTP (`I(M; C) = 0`) provides unconditional confidentiality when key length $\ge$ plaintext length and keys are never reused.
3. **Observed Live Black-Box Audit Results (`https://blockchaindorada.onrender.com`):**
   * Independently executed by Grok xAI (2026-12-03) across `k=4` (1024-D) and `k=3` (768-D) profiles: `VERIFIED_FULL_BLACKBOX`, `native_ct_rust: true`, `nist_cnsa2_enabled: true`, avalanche `125.62/256` bits, tamper rejection, `DoradaVM` atomic reentrancy rollback, and zero secret/IP leakage.

---

## 2. Threat Model & Out-of-Scope Assumptions
* **In-Scope:** QPT adversary (Shor + Grover), Harvest Now Decrypt Later (HNDL), chosen-ciphertext/tamper probes on public APIs, reentrancy exploits on `DoradaVM`, and timing/cache probes on constant-time Rust primitives.
* **Out-of-Scope:** Compromise of host OS/RAM while keys are active, operator rollback of persisted `Merkle-WOTS+` leaf indices, or external FIPS 140-3 / CMVP lab accreditation (pending).
