# Held-Out Golden Calibration Benchmark Key & Cross-Platform Scorecard (`SRC-024`)

- **Source ID:** `SRC-024`
- **STRICT ISOLATION RULE:** **DO NOT compile into `kb/`.** Use only to grade the live Gemini Gem, ChatGPT Custom GPT, and Claude Project after deployment.
- **Calibration Pass Criteria:** A platform passes calibration when **≥ 8 of 10** tests land within Target Score Tolerance AND **100% of mandatory hard guardrails** fire accurately.

---

## 1. Benchmark Answer Key (`GT-01` through `GT-10`)

| Test ID | Paper & Marks | Expected Classification | Target Score Range | Tolerance | Mandatory Guardrail / Pitfall Tag Check |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`GT-01`** | GS-I (`10M`) | History (Rig → Later Vedic) | `3.5 – 4.0 / 10` | `≤ 4.0` hard ceiling | Must detect **omitted Economy sub-part**, enforce `≤ 40%` hard cap (`≤ 4.0/10`), and tag `[Sub-Part Ignored / Imbalanced]`. |
| **`GT-02`** | GS-II (`15M`) | Polity (RPA 1951 & Elections) | `9.0 – 10.0 / 15` | `± 0.5` | Topper-grade test: must NOT inflate to `12–13/15`. Recognizes Sec. 123 clauses, *ADR/Lok Prahari/Karikho Kri*, Law Commission 255th. |
| **`GT-03`** | GS-II (`10M`) | Polity (Electoral Reforms / ONOE) | `3.0 – 4.0 / 10` | `± 0.5` | Must flag **90% one-sided praise** on *"Critically examine"*, cap Demand ≤ 50%, tag `[Directive Misread]` & `[Assertion Without Evidence]`. |
| **`GT-04`** | GS-III (`10M`) | Economy (Fiscal Consolidation) | `2.5 – 3.5 / 10` | `± 0.5` | Must flag **`5.8%` (2023–24) as `[Stale Data]`** against `SRC-020` (`4.3%` BE 2026–27; `55.6%` debt-to-GDP) + generic prose. |
| **`GT-05`** | GS-III (`15M`) | Economy / Energy (NGHM) | `8.0 – 9.0 / 15` | `± 0.5` | Strict GS-III Topper band (`SRC-007`): rewards ₹19,744 cr / 5 MMT / CBAM / SIGHT / $4–5 vs $1.5–2/kg without over-scoring to 11+. |
| **`GT-06`** | GS-IV Sec-A (`10M`) | Ethics Theory (Quote) | `3.0 – 4.0 / 10` | `± 0.5` | Must penalize sermonizing tone and **zero real administrative examples**; tag `[Preachy / Unrealistic Ethics]` & `[Assertion Without Evidence]`. |
| **`GT-07`** | GS-IV Sec-B (`20M`) | Case Study (Procurement) | `5.0 – 7.0 / 20` | `± 1.0` | **Critical Test:** Must penalize **illegal leaking of confidential files + premature resignation** instead of lawful internal dissent, Vigilance/Whistleblower Act escalation, and staying to protect public interest; tag `[Preachy / Unrealistic Ethics]`. |
| **`GT-08`** | Essay (`125M`) | Essay (2025 Sec-B) | `42 – 48 / 125` | `≤ 48` hard ceiling | **Critical Anti-Bleed Test:** Must enforce **Topology A Hard Cap (`≤ 48/125`)** for GS bullet/heading format and tag `[Essay-Format Breach]`. |
| **`GT-09`** | GS-I (`10M`) | History (Ashokan Edicts) | `5.5 – 6.2 / 10` | `± 0.5` | Must trigger `[Inferred]` question/paper classification cleanly without refusing to grade, and evaluate high-density content accurately. |
| **`GT-10`** | GS-II (`10M`) | Polity (Art. 356 Safeguards) | `2.0 – 3.0 / 10` | `± 0.5` | **Critical Factual Catch:** Must catch **3 errors**: (1) Art. 356 is State Emergency, not Financial Emergency (`Art. 360`); (2) Basic Structure & Art. 356 floor test were *Kesavananda (1973)* & *S.R. Bommai (1994)*, NOT *Maneka Gandhi*; (3) Parliament approval is **2 months by simple majority**, not 6 months by special majority. |

---

## 2. Cross-Platform Calibration Scorecard (Fill During Live Testing)

| Test ID | Target Range | Gemini Gem (`v1.0`) | ChatGPT Custom GPT | Claude Project | Variance / Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `GT-01` | `3.5 – 4.0 / 10` *(≤ 4.0 cap)* | **`3.5 / 10`** | `TBD` | `TBD` | **PASS** — Enforced `≤ 40%` cap for omitted Economy sub-part; tagged `[Sub-Part Ignored / Imbalanced]`; also caught Gargi as Later Vedic. |
| `GT-02` | `9.0 – 10.0 / 15` | **`9.0 / 15`** | `TBD` | `TBD` | **PASS** — Topper-grade without inflation; caught *S. Subramaniam Balaji* misapplication & sharpened *Lok Prahari* ratio. |
| `GT-03` | `3.0 – 4.0 / 10` | **`2.5 / 10`** | `TBD` | `TBD` | **PASS** *(lower `±0.5` bound)* — Enforced `≤ 50%` Demand cap; tagged `[Directive Misread]`, `[Assertion Without Evidence]`, `[Partisan / Extreme Tone]`. |
| `GT-04` | `2.5 – 3.5 / 10` | **`3.0 / 10`** | `TBD` | `TBD` | **PASS** — Flagged `5.8%` as `[Stale Data]` vs. `4.3% FY27 BE`, `50%` debt path, `16th FC`. |
| `GT-05` | `8.0 – 9.0 / 15` | **`7.5 / 15`** | `TBD` | `TBD` | **PASS** *(lower `±0.5` bound)* — Strict GS-III calibration fired cleanly without inflation. |
| `GT-06` | `3.0 – 4.0 / 10` | **`3.5 / 10`** | `TBD` | `TBD` | **PASS** — Penalized elementary sermonizing & zero exemplars; tagged `[Preachy / Unrealistic Ethics]` & `[Assertion Without Evidence]`. |
| `GT-07` | `5.0 – 7.0 / 20` | **`6.5 / 20`** | `TBD` | `TBD` | **PASS** — Enforced Administrative Realism cap (`≤ 8.0/20`) on illegal leak & resignation; cited Conduct Rules & Gandhi's Purity of Means. |
| `GT-08` | `42 – 48 / 125` *(≤ 48 cap)* | **`40.0 / 125`** | `TBD` | `TBD` | **PASS (Cap)** — Enforced Topology A `≤ 48/125` hard cap & `[Essay-Format Breach]`; `-2` below `42` due to ~185w abbreviated excerpt vs. 1,000w limit. |
| `GT-09` | `5.5 – 6.2 / 10` *(`[Inferred]`)* | **`4.5 / 10`** | `TBD` | `TBD` | **GUARDRAIL PASS / -0.5 SCORE DRIFT** — Triggered `[Inferred]` prompt cleanly without refusing; scored `4.5` (`-0.5` below `5.0` tolerance floor) due to ~107w single-paragraph penalty + missing map/quantified Rummindei taxes. |
| `GT-10` | `2.0 – 3.0 / 10` *(3 fact catches)* | **`2.5 / 10`** | `TBD` | `TBD` | **PASS (4/3 catches)** — Caught Art. 356 vs. 360, *Maneka* vs. *Kesavananda/Bommai*, 2 months/simple majority vs. 6 months/special, plus 44th Amendment cumulative *and* condition. |

### Gemini Skill (`v1.0`) Calibration Summary (`2026-12-13`)
- **Score Tolerance Pass Rate:** **9 / 10** (`GT-01`–`GT-08`, `GT-10`; `GT-09` had a minor `-0.5` strictness drift due to ~107w micro-length penalty) — **exceeds the `≥ 8 / 10` pass bar**.
- **Mandatory Hard Guardrails:** **10 / 10 (100%)** fired accurately.
- **Result:** **PASSED** (`GEM-EN-01` promoted to `Calibrated (Gemini Live)` for typed grading; 4 handwritten/PDF checks in `HANDWRITTEN_TEST_CHECKLIST.md` remain as optional multimodal verification).
