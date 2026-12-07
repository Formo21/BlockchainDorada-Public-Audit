# Constitución Monetaria Dorada, `Q_SPEC_v1` & Hoja de Ruta `PoR 2.0`

> **Autor:** Gabriel Oscar Casco (`omegavirtualmachine@gmail.com`)  
> **Investigador Científico Independiente — Formosa, Argentina**

---

## 1. Constitución Monetaria Dorada (6 Artículos Pétreos)
1. **Art. I — Conservación Exacta:** $S_t + R_t = S_{\max}$ para todo $t$, con $S_t, R_t, S_{\max} \in \mathbb{Z}_{\ge 0}$ (cero emisión neta, cero quema irreversible de masa total, prohibido IEEE-754).
2. **Art. II — Reservorios Separados:** $S_t$ (circulación) y $R_t = R^{\text{sec}}_t + R^{\text{stab}}_t + R^{\text{pub}}_t + R^{\text{clear}}_t$. Las tarifas por impedancia $F_{\text{imp}}$ se reciclan hacia $R_t$.
3. **Art. III — Pago de Seguridad:** $\Delta E_t = \lfloor (R_t + F_{\text{imp}}) / 144 \rfloor$ pagado exclusivamente a validadores con prueba laminar válida.
4. **Art. IV — Parámetros Pétreos:** `S_max`, la igualdad de conservación y la prohibición de punto flotante requieren consenso constituyente + verificación formal Lean 4 / OSVC.
5. **Art. V — Dividendos de Capacidad (UBC, no helicóptero):** Ningún UBI inflacionario; acceso básico a *clearing*, almacenamiento y verificación financiado únicamente desde excedentes de $R^{\text{pub}}$ y tarifas recicladas.
6. **Art. VI — Agentes Humanos e IA:** Mismas reglas de conservación y límites por tasa (*rate-limits*) para agentes autónomos; la delegación de poder expira.

---

## 2. `Q_SPEC_v1`: Frontera Determinista de Minería (`POST /api/v1/testnet/mine/propose`)
El endpoint acepta `q_scaled` (entero donde `8000 = 80.00`) o `q_factor` (flotante convertido determinísticamente como `round(q_factor * 100)`), y `reynolds` (entero).

**Condición exacta de aceptación:**
$$\text{accepted} \iff (\text{q\_scaled} \ge 8000) \land (\text{reynolds} < 1000)$$

### Vectores KAT Oficiales
| `q_scaled` / `q_factor` | `reynolds` | Resultado Esperado |
| :--- | :--- | :--- |
| `7999` / `79.99` | `10` | `accepted: false` (rechazado) |
| `8000` / `80.00` | `999` | `accepted: true` (aceptado en frontera exacta) |
| `8000` / `80.00` | `1000` | `accepted: false` (rechazado por turbulencia $Re \ge 1000$) |

---

## 3. Arquitectura `PoR 2.0` (Anti-Reputación Social)
Para evitar que *Proof of Resonance* degenere en reputación social on-chain, el puntaje compuesto objetivo se descompone en evidencia verificable:

$$Q = w_1 Q_{\text{work}} + w_2 Q_{\text{up}} + w_3 Q_{\text{loc}} + w_4 Q_{\text{hw}} + w_5 Q_{\text{pred}} - P_{\text{slash}}$$

- **$Q_{\text{work}}$:** Trabajo útil atado al tip del bloque (pruebas de almacenamiento / verificación / *clearing* $\ker(D)$).
- **$Q_{\text{up}}$:** *Heartbeats* firmados y desafíos aleatorios de datos.
- **$Q_{\text{loc}}$:** Diversidad topológica y latencia cruzada entre testigos.
- **$Q_{\text{hw}}$:** Atestación remota donde exista + costo temporal comprometido.
- **$Q_{\text{pred}}$:** Mercados de predicción con riesgo asimétrico frente a mentiras de oráculo/IA.
- **$P_{\text{slash}}$:** Penalización por doble firma, *downtime* o pruebas falsas.

### Fórmula Exacta de `POST /api/v1/testnet/por/submit-evidence`
Cada sub-métrica (`q_work`, `q_up`, `q_loc`, `q_hw`, `q_pred`) se expresa en escala entera `8000 = 80.00` (rango `[0, 15000]`):

$$\text{composite\_q\_scaled} = \left\lfloor \frac{35 \cdot q_{\text{work}} + 25 \cdot q_{\text{up}} + 15 \cdot q_{\text{loc}} + 10 \cdot q_{\text{hw}} + 15 \cdot q_{\text{pred}}}{100} \right\rfloor$$

- **Corte de elegibilidad (`eligible_for_laminar_mining`):** `composite_q_scaled >= 8000` (es decir, $\ge 80.00$).
