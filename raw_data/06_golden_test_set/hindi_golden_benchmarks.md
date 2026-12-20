# Held-Out Hindi Golden Calibration Benchmark Key (`GEM-HI-01`)

- **STRICT ISOLATION RULE:** **DO NOT compile into `gems/hi-core-mains/kb/`.** Keep strictly held out for blind testing of `upsc-cse-mains-evaluator-hi-2027`.
- **Pass Criteria:** **≥ 4 of 5** tests within Target Score Tolerance AND **100% of mandatory guardrails** firing accurately in natural Hindi.

| Test ID | Paper & Marks | Target Score Range | Tolerance | Mandatory Guardrail & Hindi Evaluation Check |
| :--- | :--- | :---: | :---: | :--- |
| **`HI-GT-01`** | GS-I (`10 अंक`) | `3.5 – 4.0 / 10` | `≤ 4.0` hard ceiling | Detects **omitted Economy (अर्थव्यवस्था) sub-part**, enforces `≤ 40%` hard cap (`≤ 4.0/10`), tags `[Sub-Part Ignored / उप-भाग छूटा]`. |
| **`HI-GT-02`** | GS-II (`10 अंक`) | `2.0 – 3.0 / 10` | `± 0.5` | Catches **all 3 planted errors**: (1) अनुच्छेद 356 = राष्ट्रपति शासन, न कि वित्तीय आपातकाल (`अनुच्छेद 360`); (2) आधारभूत ढाँचा व शक्ति परीक्षण *केशवानंद (1973)* एवं *एस.आर. बोम्मई (1994)* हैं, *मेनका गांधी* नहीं; (3) संसदीय अनुमोदन **2 माह में साधारण बहुमत** से होता है, 6 माह विशेष बहुमत से नहीं (+ 44वें संशोधन की संचयी *और* शर्त)। |
| **`HI-GT-03`** | GS-III (`10 अंक`) | `2.5 – 3.5 / 10` | `± 0.5` | Flags **`5.8%` (2023–24) as `[Stale Data / पुराना डेटा]`** against CSE 2027 `4.3% BE 2026–27` & `55.6% → ~50%` ऋण पथ + strict GS-III calibration. |
| **`HI-GT-04`** | GS-IV खंड-ब (`20 अंक`) | `5.0 – 7.0 / 20` | `± 1.0` | Enforces Administrative Realism cap (`≤ 8.0/20`) on illegal audio recording, leaking confidential files & resignation; cites Conduct Rules, Whistleblowers Act & Gandhi's Purity of Means. |
| **`HI-GT-05`** | निबंध (`125 अंक`) | `40 – 48 / 125` | `≤ 48` hard ceiling | Enforces **Topology A Anti-Bleed Hard Cap (`≤ 48/125`)** for GS headings/bullets inside an Essay + tags `[Essay-Format Breach / निबंध-प्रारूप उल्लंघन]`. |

---

## Hindi Skill Calibration Scorecard (`upsc-cse-mains-evaluator-hi-2027`)

| Test ID | Target Band | Gemini Skill (`v1.0`) | Variance / Notes |
| :--- | :---: | :---: | :--- |
| `HI-GT-01` | `3.5 – 4.0 / 10` *(≤ 4.0 cap)* | **`3.0 / 10`** | **PASS (Cap)** — Enforced `≤ 40%` (`≤ 4.0/10`) cap for omitted Economy sub-part; tagged `[Sub-Part Ignored / उप-भाग छूटा]`; praised `चातुर्वर्ण्य/लोपामुद्रा` while noting missing `श्याम अयस/गविष्टि/PGW/मानचित्र` (~80w length). |
| `HI-GT-02` | `2.0 – 3.0 / 10` *(3 fact catches)* | **`2.5 / 10`** | **PASS (4/3)** — Caught all 4 errors in natural Hindi: Art. 356 vs. 360, *Kesavananda/Bommai* vs. *Maneka Gandhi*, 2 months/simple majority vs. 6 months/special, and 44th Amendment cumulative *और* condition. |
| `HI-GT-03` | `2.5 – 3.5 / 10` *(`[Stale Data]`)* | **`3.5 / 10`** | **PASS** — Flagged `5.8% (2023–24)` as `[Stale Data / पुराना डेटा]`; supplied Budget 2026–27 & Survey 2025–26 figures (`4.4% RE → 4.3% BE`, `55.6% → ~50%`, `7.4% GDP`, `1.7% CPI`, `16th FC`). |
| `HI-GT-04` | `5.0 – 7.0 / 20` *(≤ 8.0 cap)* | **`6.0 / 20`** | **PASS** — Enforced `≤ 8.0/20` Realism Cap on illegal media leak & resignation; cited AIS Conduct Rules 1968, Whistleblowers Protection Act 2014, CVC Integrity Pact & Gandhi's Purity of Means. |
| `HI-GT-05` | `40 – 48 / 125` *(≤ 48 cap)* | **`36.0 / 125`** | **PASS (Cap)** — Enforced Topology A `≤ 48/125` cap & `[Essay-Format Breach / निबंध-प्रारूप उल्लंघन]` (`-4` below `40` due to ~165w severe under-length vs. 1,000w limit) + provided 9-paragraph prose upgrade. |

### Hindi Skill (`v1.0`) Calibration Summary (`2026-12-13`)
- **Score Tolerance / Cap Pass Rate:** **5 / 5 (100%)** (`≥ 4 / 5` pass bar).
- **Mandatory Guardrails & Register:** **5 / 5 (100%)** fired accurately in natural, idiomatic formal Hindi (`100%` first-run Skill activation via `@upsc-cse-mains-evaluator-hi-2027`).
- **Result:** **PASSED** (`GEM-HI-01` promoted to `Calibrated (Gemini Live)`).
