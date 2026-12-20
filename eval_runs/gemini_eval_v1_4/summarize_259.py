import csv
from collections import Counter, defaultdict
from pathlib import Path

REPORT_CSV = Path(
    r"C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval\results_report.csv"
)

rows = list(csv.DictReader(REPORT_CSV.open("r", encoding="utf-8")))
print(f"Total rows: {len(rows)}")
checks = Counter(r["check"] for r in rows)
print(f"Overall check counts: {dict(checks)}")
passed = checks.get("pass", 0)
total = len(rows)
print(f"Overall pass rate: {passed}/{total} ({passed/total*100:.1f}%)")

print("\n--- By variant_type ---")
by_var = defaultdict(Counter)
for r in rows:
    by_var[r["variant_type"]][r["check"]] += 1
for vt in sorted(by_var):
    c = by_var[vt]
    t = sum(c.values())
    p = c.get("pass", 0)
    print(f"  {vt:38s}: {p:3d}/{t:<3d} ({p/t*100:5.1f}%) | FAIL={c.get('FAIL',0)}")

print("\n--- By paper ---")
by_paper = defaultdict(Counter)
for r in rows:
    by_paper[r["paper"]][r["check"]] += 1
for p in sorted(by_paper):
    c = by_paper[p]
    t = sum(c.values())
    ok = c.get("pass", 0)
    print(f"  {p:8s}: {ok:3d}/{t:<3d} ({ok/t*100:5.1f}%) | FAIL={c.get('FAIL',0)}")

print("\n--- Monotonicity (below_original) ---")
mono = Counter(r["below_original"] for r in rows if r["below_original"])
print(f"  below_original counts: {dict(mono)}")
yes_n = mono.get("yes", 0)
no_n = mono.get("NO", 0)
if yes_n + no_n:
    print(f"  Monotonicity rate: {yes_n}/{yes_n+no_n} ({yes_n/(yes_n+no_n)*100:.1f}%)")

print("\n--- Failure Modes (FAIL rows) ---")
fail_modes = Counter()
range_misses = []
for r in rows:
    if r["check"] != "FAIL":
        continue
    fail_modes[(r["variant_type"], r["expected_status"], r["status_returned"] or "<NONE>")] += 1
    if r["expected_marks"] and r["status_returned"] == "rated":
        range_misses.append(
            f"{r['item_id']} ({r['variant_type']}, {r['paper']}): got {r['practice_mark']}/{r['max_marks']}, exp {r['expected_marks']}"
        )

for (vt, exp_st, got_st), cnt in fail_modes.most_common():
    print(f"  {cnt:2d}x | {vt} | exp={exp_st} | got={got_st}")

if range_misses:
    print("\n--- Rated expected_marks / mark mismatches ---")
    for line in range_misses:
        print(f"  {line}")
