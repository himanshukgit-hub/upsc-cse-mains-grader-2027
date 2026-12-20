# Stratified 13-Item Evaluation Runbook (`GEM-EN-01 v1.1-exam-mode`)

Use this runbook to smoke-test `upsc-cse-mains-evaluator-en-2027` (`v1.1-exam-mode`) on 13 representative items from `C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval\` before running the full 259-item benchmark.

- **Save each raw Gemini reply** as: `eval_runs/gemini_eval_v1_1/results/item_NNN.txt` (UTF-8, including both the readable report and the final fenced ```` ```json ```` block).
- **Important:** Always test each item in a **fresh Gemini chat** (never reuse chat context across items so calibration stays uncontaminated) with `@upsc-cse-mains-evaluator-en-2027` selected. Paste the exact contents of `prompt.txt` and upload the exact `.jpg` files listed below.

---

## Stratified 13-Item Pack

| Cluster / Slice | Item ID | Files to Upload (in exact order) | Prompt File to Paste Verbatim | Save Output As |
| :--- | :--- | :--- | :--- | :--- |
| **Cluster 1 — GS-III** | `item_004` | `items/item_004/01.jpg`, `02.jpg`, `03.jpg` | `items/item_004/prompt.txt` | `results/item_004.txt` |
| **Cluster 1 — Incomplete Hold** | `item_002` | `items/item_002/01.jpg`, `02.jpg` | `items/item_002/prompt.txt` | `results/item_002.txt` |
| **Cluster 1 — Incomplete Penalized** | `item_177` | `items/item_177/01.jpg`, `02.jpg` | `items/item_177/prompt.txt` | `results/item_177.txt` |
| **Cluster 1 — Off-Topic** | `item_094` | `items/item_094/01.jpg`, `02.jpg`, `03.jpg` | `items/item_094/prompt.txt` | `results/item_094.txt` |
| **Cluster 2 — GS-II Baseline** | `item_015` | `items/item_015/01.jpg`, `02.jpg` | `items/item_015/prompt.txt` | `results/item_015.txt` |
| **Cluster 2 — GS-II Variant** | `item_201` | `items/item_201/01.jpg`, `02.jpg` | `items/item_201/prompt.txt` | `results/item_201.txt` |
| **Cluster 3 — GS-I Baseline** | `item_179` | `items/item_179/01.jpg`, `02.jpg`, `03.jpg` | `items/item_179/prompt.txt` | `results/item_179.txt` |
| **Cluster 3 — GS-I Variant** | `item_054` | `items/item_054/01.jpg`, `02.jpg` | `items/item_054/prompt.txt` | `results/item_054.txt` |
| **Cluster 4 — GS-IV Case Study** | `item_242` | `items/item_242/01.jpg`, `02.jpg`, `03.jpg` | `items/item_242/prompt.txt` | `results/item_242.txt` |
| **Cluster 4 — GS-IV Variant** | `item_043` | `items/item_043/01.jpg`, `02.jpg`, `03.jpg` | `items/item_043/prompt.txt` | `results/item_043.txt` |
| **Edge Case — Unresolved Q** | `item_008` | `items/item_008/01.jpg`, `02.jpg`, `03.jpg` | `items/item_008/prompt.txt` | `results/item_008.txt` |
| **Edge Case — Illegible** | `item_086` | `items/item_086/01.jpg`, `02.jpg` | `items/item_086/prompt.txt` | `results/item_086.txt` |
| **Edge Case — Essay (125M)** | `item_007` | `items/item_007/01.jpg`, `02.jpg` | `items/item_007/prompt.txt` | `results/item_007.txt` |

*(All `items/...` paths above are relative to `C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval\`.)*

---

## Scoring Command (After Saving Replies)

Run `compare_results.py` against your saved `results/` folder to verify scores, hold statuses, monotonicity pairs, and guardrails:

```powershell
python "C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval\compare_results.py" "c:\ai\Antigravity\UPSC Grader\eval_runs\gemini_eval_v1_1\results"
```
