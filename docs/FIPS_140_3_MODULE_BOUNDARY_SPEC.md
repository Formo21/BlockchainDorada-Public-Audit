# Especificación de Frontera de Módulo Criptográfico (Camino a FIPS 140-3): `casco_pqc_ct`

> **Autor:** Gabriel Oscar Casco (`omegavirtualmachine@gmail.com`)  
> **Investigador Científico Independiente — Formosa, Argentina**

---

## 1. Definición de la Frontera Criptográfica (*Cryptographic Module Boundary*)
El módulo nativo **`casco_pqc_ct`** (compilado en Rust hacia `libcasco_pqc_ct.so` / `casco_pqc_ct.dll`) constituye la frontera de ejecución en tiempo constante (*software module*, nivel objetivo FIPS 140-3 Level 1) para:
- Comparación en tiempo constante (`ct_memeq`)
- Borrado volátil de memoria sensible (`ct_zeroize` usando `core::ptr::write_volatile` + `compiler_fence(Ordering::SeqCst)`)
- Multiplicación polinomial negacíclica en tiempo constante en $\mathbb{Z}_{3329}[X]/(X^n + 1)$ (`ct_poly_mul_negacyclic`)

---

## 2. Puertos e Interfaces Lógicas
| Puerto Lógico | Interfaz FFI (`extern "C"`) | Propósito |
| :--- | :--- | :--- |
| **Entrada/Salida de Datos & Verificación** | `ct_memeq(a, b, len) -> u8` | Comparación sin ramificaciones dependientes de secretos. |
| **Control / Zeroización** | `ct_zeroize(ptr, len)` | Limpieza garantizada de claves efímeras y semillas antes de liberar memoria. |
| **Procesamiento Algebraico** | `ct_poly_mul_negacyclic(a, b, out, n)` | Operación polinomial sin saltos condicionales sobre datos secretos. |

---

## 3. Máquina de Estados Finitos (FSM) & Auto-Tests (KAT)
1. **Power-On / Load:** Verificación de disponibilidad de `libcasco_pqc_ct` al iniciar `dorada_api_server.py` (`NATIVE_CT_ENABLED = True`).
2. **Pre-Operational Self-Test:** Validación de `ct_memeq` (igualdad y desigualdad en 1 bit) y Known-Answer Test (KAT) sobre `ML-KEM-1024` / `ML-DSA-87` / `PHI256-v2` mediante `POST /api/v1/audit/full`.
3. **Zeroization State:** Limpieza explícita de buffers sensibles tras completar operaciones criptográficas.
4. **Pendiente para Acreditación Formal:** Evaluación documental y de laboratorio acreditado NVLAP/CMVP para certificación oficial FIPS 140-3.
