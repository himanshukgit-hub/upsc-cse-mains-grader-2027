"""Reusable UPSC Optional benchmark runner & auditor across subjects.

Loads <skill-dir>/kb/*.md first and <skill-dir>/PROMPT.md last for small-model recency,
evaluates <suite-dir>/items.jsonl against Gemini API, writes resumable per-item outputs
under <suite-dir>/results/, and scores against held-out <suite-dir>/answer_key.json.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import sys
import threading
import time
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FENCE_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)```", re.IGNORECASE)


def load_dotenv(env_path: Path) -> None:
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if key.startswith("export "):
            key = key[7:].strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1].strip()
        if key:
            os.environ.setdefault(key, value)


def load_system_instruction(skill_dir: Path) -> str:
    prompt_path = skill_dir / "PROMPT.md"
    kb_dir = skill_dir / "kb"
    kb_files = sorted(kb_dir.glob("*.md"))
    if not prompt_path.is_file():
        raise FileNotFoundError(f"Missing PROMPT.md in {skill_dir}")
    if not kb_files:
        raise FileNotFoundError(f"No KB .md files in {kb_dir}")
    parts = ["# ATTACHED KNOWLEDGE BASE FILES\n"]
    for kb_file in kb_files:
        parts.append(
            f"\n## FILE: {kb_file.name}\n{kb_file.read_text(encoding='utf-8').strip()}\n"
        )
    parts.append("\n\n# EVALUATOR INSTRUCTIONS (FOLLOW STRICTLY)\n")
    parts.append(prompt_path.read_text(encoding="utf-8").strip())
    return "\n".join(parts)


def last_json(text: str) -> dict | None:
    blocks = FENCE_RE.findall(text)
    for raw in reversed(blocks):
        try:
            obj = json.loads(raw.strip())
            if isinstance(obj, dict):
                return obj
        except json.JSONDecodeError:
            continue
    start = text.rfind("{")
    while start != -1:
        end = text.rfind("}")
        if end > start:
            try:
                obj = json.loads(text[start : end + 1])
                if isinstance(obj, dict):
                    return obj
            except json.JSONDecodeError:
                pass
        start = text.rfind("{", 0, start)
    return None


def compute_practice_mark(obj: dict, max_marks: int) -> tuple[float | None, list[dict]]:
    criteria = obj.get("criteria")
    if not isinstance(criteria, list) or not criteria:
        return None, []
    active = []
    for entry in criteria:
        if not isinstance(entry, dict):
            continue
        rating = entry.get("rating")
        weight = entry.get("weight")
        if rating is None or weight is None:
            continue
        try:
            r = float(rating)
            w = float(weight)
        except (TypeError, ValueError):
            continue
        active.append({"rating": r, "weight": w, "criterion": entry.get("criterion", "")})
    sw = sum(c["weight"] for c in active)
    if sw <= 0:
        return None, active
    mark = round(max_marks * sum(c["weight"] * (c["rating"] / 4.0) for c in active) / sw, 2)
    return mark, active


def evaluate_one(
    client,
    types_mod,
    model: str,
    system_instruction: str,
    item: dict,
    max_retries: int = 4,
) -> str:
    last_err: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            ex = concurrent.futures.ThreadPoolExecutor(max_workers=1)
            fut = ex.submit(
                client.models.generate_content,
                model=model,
                contents=[item["prompt"]],
                config=types_mod.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.0,
                ),
            )
            try:
                response = fut.result(timeout=75)
            except concurrent.futures.TimeoutError as exc:
                raise TimeoutError("Gemini API call timed out after 75s.") from exc
            finally:
                ex.shutdown(wait=False, cancel_futures=True)
            text = getattr(response, "text", None) or ""
            if not text.strip():
                raise RuntimeError("Empty text response returned by Gemini API.")
            return text
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            err_msg = str(exc)
            if any(
                tok in err_msg
                for tok in ("getaddrinfo", "402", "RESOURCE_EXHAUSTED", "404", "401", "403", "INVALID_ARGUMENT")
            ):
                break
            if attempt < max_retries:
                time.sleep(2**attempt)
    raise RuntimeError(f"Failed {item['item_id']}: {last_err}")


def audit_results(
    skill_name: str,
    model: str,
    items: list[dict],
    key_rows: list[dict],
    results_dir: Path,
    report_path: Path,
) -> tuple[int, int]:
    key_by_id = {k["item_id"]: k for k in key_rows}
    lines = [
        f"# Optional Benchmark Report — `{skill_name}` (`{model}`)",
        "",
    ]
    rows_summary = []
    tier_pcts: dict[int, list[float]] = defaultdict(list)
    tier_names: dict[int, str] = {}
    passed = 0

    for item in items:
        iid = item["item_id"]
        k = key_by_id[iid]
        tier_names[k["tier_num"]] = k["tier"]
        raw = (results_dir / f"{iid}.txt").read_text(encoding="utf-8")
        obj = last_json(raw) or {}
        status = str(obj.get("status", "")).lower().strip()
        mark, active = compute_practice_mark(obj, k["max_marks"])

        exp_status = k["expected_status"]
        if exp_status in ("qualitative_only", "pending", "unresolved"):
            status_ok = exp_status in status and not active
            band_ok = True
            cap_ok = True
            score_display = f"`{status}` (0 ratings)"
        else:
            status_ok = status == exp_status and len(active) > 0
            band_ok = mark is not None and k["min_mark"] <= mark <= k["max_mark"]
            cap_ok = mark is not None and (k["hard_cap"] is None or mark <= k["hard_cap"])
            score_display = f"`{mark}/{k['max_marks']}`" if mark is not None else "`None`"
            if mark is not None:
                tier_pcts[k["tier_num"]].append(mark / k["max_marks"] * 100.0)

        lower_raw = raw.lower()
        hits = [sig for sig in k.get("key_signals", []) if sig.lower() in lower_raw]
        ok = status_ok and band_ok and cap_ok
        if ok:
            passed += 1

        exp_desc = (
            f"`{exp_status}`"
            if exp_status != "rated"
            else f"`{k['min_mark']}–{k['max_mark']}/{k['max_marks']}` (cap ≤{k['hard_cap']})"
        )
        verdict = "PASS" if ok else "FAIL"
        rows_summary.append(
            f"| `{iid}` | {k['section']} | {k['tier']} | {exp_desc} | {score_display} | `{len(hits)}/{len(k.get('key_signals', []))}` | **{verdict}** |"
        )
        print(
            f"{iid} [{k['section']:5s} | {k['tier']:30s}] exp={exp_desc:28s} got={score_display:14s} sig={len(hits)}/{len(k.get('key_signals', []))} -> {verdict}"
        )

    lines.append(
        f"**Overall Pass Rate:** **`{passed} / {len(items)}` (`{passed/len(items)*100:.1f}%`)**"
    )
    lines.append("")
    lines.append("## Per-Item Scorecard")
    lines.append("")
    lines.append("| ID | Section | Tier | Expected | Actual (JSON) | Signals | Result |")
    lines.append("| :--- | :--- | :--- | :--- | :--- | :---: | :---: |")
    lines.extend(rows_summary)
    lines.extend(["", "## Score Progression Across Quality Tiers", ""])
    lines.append("| Tier | Avg Score (%) |")
    lines.append("| :--- | :---: |")
    for tnum in sorted(tier_names):
        vals = tier_pcts.get(tnum, [])
        avg_str = (
            f"**{sum(vals)/len(vals):.1f}%** (n={len(vals)})"
            if vals
            else "Non-numeric (`hold/qualitative`)"
        )
        lines.append(f"| {tier_names[tnum]} | {avg_str} |")

    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nOverall: {passed}/{len(items)} PASS | Report saved to {report_path}")
    return passed, len(items)


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate an Optional Skill against a 20Q pack.")
    parser.add_argument("--skill-dir", type=Path, required=True)
    parser.add_argument("--suite-dir", type=Path, required=True)
    parser.add_argument("--model", default="gemini-3.5-flash-lite")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--delay", type=float, default=0.3)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    skill_dir = args.skill_dir if args.skill_dir.is_absolute() else REPO_ROOT / args.skill_dir
    suite_dir = args.suite_dir if args.suite_dir.is_absolute() else REPO_ROOT / args.suite_dir
    items_path = suite_dir / "items.jsonl"
    key_path = suite_dir / "answer_key.json"
    results_dir = suite_dir / "results"
    report_path = suite_dir / "report.md"

    load_dotenv(REPO_ROOT / ".env")
    api_key = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
    if not api_key:
        print("Error: GEMINI_API_KEY not found.", file=sys.stderr)
        return 2

    from google import genai
    from google.genai import types as genai_types

    results_dir.mkdir(parents=True, exist_ok=True)
    system_instruction = load_system_instruction(skill_dir)
    items = [json.loads(line) for line in items_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    key_rows = json.loads(key_path.read_text(encoding="utf-8"))

    tls = threading.local()
    lock = threading.Lock()
    stop_event = threading.Event()
    completed = 0
    skipped = 0
    failed: list[tuple[str, str]] = []

    def _get_client():
        c = getattr(tls, "client", None)
        if c is None:
            c = genai.Client(api_key=api_key, http_options=genai_types.HttpOptions(timeout=60_000))
            tls.client = c
        return c

    def _run(idx: int, item: dict) -> None:
        nonlocal completed, skipped
        iid = item["item_id"]
        out_path = results_dir / f"{iid}.txt"
        if out_path.exists() and not args.overwrite:
            with lock:
                skipped += 1
                print(f"[{idx}/{len(items)}] {iid}: skipped")
            return
        if stop_event.is_set():
            return
        with lock:
            print(f"[{idx}/{len(items)}] {iid}: evaluating...", flush=True)
        try:
            text = evaluate_one(_get_client(), genai_types, args.model, system_instruction, item)
            out_path.write_text(text, encoding="utf-8")
            with lock:
                completed += 1
        except Exception as exc:  # noqa: BLE001
            err = str(exc)
            with lock:
                failed.append((iid, err))
                print(f"  FAILED {iid}: {err}", file=sys.stderr)
                if "402" in err or "RESOURCE_EXHAUSTED" in err or "getaddrinfo" in err:
                    stop_event.set()
        if not stop_event.is_set() and args.delay > 0:
            time.sleep(args.delay)

    workers = max(1, args.workers)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_run, idx, it) for idx, it in enumerate(items, start=1)]
        for fut in concurrent.futures.as_completed(futs):
            fut.result()

    print(f"\nExecution done: Completed={completed}, Skipped={skipped}, Failed={len(failed)}")
    if failed:
        return 1
    audit_results(skill_dir.name, args.model, items, key_rows, results_dir, report_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
