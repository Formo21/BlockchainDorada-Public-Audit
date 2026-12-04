/-
  Principia Computatoria Topologica - Post-Quantum Cryptographic Invariants
  Author: Gabriel Oscar Casco (Independent Researcher, Formosa, Argentina)
  Email: omegavirtualmachine@gmail.com

  Formalizes exact discrete invariants for Casco-PQC:
    1. Shannon OTP exact involutivity over 64-bit words (I(M; C) = 0 regime).
    2. Hardware PQC_ZERO annihilation invariant.
    3. Ramanujan expander spectral gap integer condition (d = 6).
    4. Exact modular F_p (Mersenne prime 2^61 - 1) non-overflow bound.
-/

import PrincipiaComputatoria.Axioms

namespace PrincipiaComputatoria

/-- Theorem 1: Exact involutivity of bitwise XOR OTP on 64-bit words: (m ^^^ k) ^^^ k = m. -/
theorem shannon_otp_involution_u64 (m k : UInt64) :
  (m ^^^ k) ^^^ k = m := by
  simp [UInt64.xor_assoc]

/-- Theorem 2: Self-annihilation under XOR (key zeroization): k ^^^ k = 0. -/
theorem pqc_zero_xor_annihilation (k : UInt64) :
  k ^^^ k = 0 := by
  simp

/-- Theorem 3: Ramanujan spectral gap integer condition 4*d^2 - 28*d + 25 > 0 holds at d = 6. -/
theorem ramanujan_expander_d6_spectral_gap :
  4 * (6 : Nat) ^ 2 - 28 * 6 + 25 > 0 := by
  decide

/-- Theorem 4: Mersenne prime F_p modulus p = 2^61 - 1 is strictly positive and > 2^60. -/
theorem rngrf_mersenne_61_bound :
  let p : Nat := 2 ^ 61 - 1
  p > 2 ^ 60 := by
  decide

/-- Theorem 5: Ring-LWE modulus q = 3329 is strictly greater than 1 and odd. -/
theorem plle_modulus_3329_valid :
  (3329 : Nat) > 1 ∧ 3329 % 2 = 1 := by
  decide

end PrincipiaComputatoria
