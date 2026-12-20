# Deployment Guide — UPSC CSE Mains Qualifying Paper A: Hindi (`QUAL-HI-A-01`, CSE 2027)

## 1. Skill Identity
- **Skill ID / Slug:** `QUAL-HI-A-01` (`upsc-cse-qualifying-paper-a-hindi-2027`)
- **Paper Scope:** UPSC CSE Mains Compulsory Qualifying Paper A — Indian Language (**Hindi**), **300 Marks**, **3 Hours**, **25% Qualifying Cutoff (`75 / 300`)**.
- **Prompt File:** `gems/qualifying/paper-a-hindi/PROMPT.md` (`< 7,500` chars)
- **Knowledge Base:** `gems/qualifying/paper-a-hindi/kb/` (`10` Markdown files, `01`–`10`)
- **Evaluation Suite:** `eval_runs/qualifying/paper_a_hindi_v1_0/` (`items.jsonl` + `answer_key.json`, 20 items `QH01`–`QH20`)

## 2. Gemini Gem / System Instruction Setup
1. Concatenate `kb/01_*.md` through `kb/10_*.md` as the attached Knowledge Base (or upload all 10 `.md` files into a Gemini Gem's Knowledge section).
2. Paste the contents of `PROMPT.md` into the Gem's **System Instructions** field.
3. Recommended model settings for automated grading: `temperature = 0.0`.

## 3. Question Types & Weightage Supported
| Question | Section | Marks | Target Length | Key Guardrail |
| :--- | :--- | :---: | :--- | :--- |
| **Q1** | निबंध (Short Essay) | `100M` | ~600 words | No GS bullets; `<=40/100` if format/length breached |
| **Q2** | गद्यांश बोध (Comprehension) | `60M` (`5×12M`) | Own words | Verbatim lifting capped `<=40%` |
| **Q3** | संक्षेपण (Précis Writing) | `60M` | ~1/3rd on grid sheet | >+15% excess or verbatim lifting capped `<=35%` (`<=21/60`) |
| **Q4** | अंग्रेज़ी → हिंदी अनुवाद | `20M` | Faithful prose | Machine-ese / meaning distortion capped `<=40%` (`<=8/20`) |
| **Q5** | हिंदी → अंग्रेज़ी अनुवाद | `20M` | Faithful prose | Machine-ese / tense distortion capped `<=40%` (`<=8/20`) |
| **Q6** | व्याकरण, मुहावरे, वाक्य-शुद्धि एवं शब्दावली | `40M` | Objective/short | Strict orthography (*वर्तनी*) & usage |

## 4. Running the Benchmark Suite
From the repository root:
```powershell
python eval_runs/optionals/eval_optional_suite.py `
  --skill-dir gems/qualifying/paper-a-hindi `
  --suite-dir eval_runs/qualifying/paper_a_hindi_v1_0 `
  --model gemini-2.5-flash
```

## 5. Qualification Verdict Bands (Full 300M Mock)
- **`DISQUALIFIED (< 75/300)`:** Paper fails qualifying cutoff; GS/Essay/Optional papers are not evaluated by UPSC.
- **`BORDERLINE (75–95/300)`:** Barely passes; vulnerable to strict examiner marking or *वर्तनी* deductions.
- **`QUALIFIED (PASS >= 75/300)` (Safe Zone `105+/300`):** Comfortable margin ensuring zero risk to main merit papers.
