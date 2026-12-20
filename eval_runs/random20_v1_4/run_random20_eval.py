"""Run the 20-question synthetic UPSC CSE Mains benchmark and audit Skill accuracy."""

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

BASE_DIR = Path(__file__).resolve().parent
REPO_ROOT = BASE_DIR.parents[1]
PROMPT_PATH = REPO_ROOT / "gems" / "en-core-mains" / "PROMPT.md"
KB_DIR = REPO_ROOT / "gems" / "en-core-mains" / "kb"
ITEMS_PATH = BASE_DIR / "random20_items.jsonl"
KEY_PATH = BASE_DIR / "random20_answer_key.json"
RESULTS_DIR = BASE_DIR / "results"
REPORT_PATH = BASE_DIR / "random20_report.md"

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


def load_system_instruction(prompt_path: Path, kb_dir: Path) -> str:
    kb_files = sorted(kb_dir.glob("*.md"))
    if not kb_files:
        raise FileNotFoundError(f"No KB files found in {kb_dir}")
    parts = ["# ATTACHED KNOWLEDGE BASE FILES\n"]
    for kb_file in kb_files:
        parts.append(f"\n## FILE: {kb_file.name}\n{kb_file.read_text(encoding='utf-8').strip()}\n")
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
            if any(tok in err_msg for tok in ("402", "RESOURCE_EXHAUSTED", "404", "401", "403", "INVALID_ARGUMENT")):
                break
            if attempt < max_retries:
                time.sleep(2**attempt)
    raise RuntimeError(f"Failed {item['item_id']}: {last_err}")


def audit_results(items: list[dict], key_rows: list[dict], results_dir: Path) -> str:
    key_by_id = {k["item_id"]: k for k in key_rows}
    lines = [
        "# Random 20-Question Benchmark Report (`GEM-EN-01 v1.4-exam-mode` | `gemini-3.5-flash-lite`)",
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
        if exp_status == "qualitative_only":
            status_ok = status == "qualitative_only" and not active
            band_ok = True
            cap_ok = True
            score_display = f"`{status}` (0 ratings)"
        else:
            status_ok = status == exp_status and len(active) > 0
            band_ok = mark is not None and k["min_mark"] <= mark <= k["max_mark"]
            cap_ok = mark is not None and mark <= k["hard_cap"]
            score_display = f"`{mark}/{k['max_marks']}`" if mark is not None else "`None`"
            if mark is not None:
                tier_pcts[k["tier_num"]].append(mark / k["max_marks"] * 100.0)

        lower_raw = raw.lower()
        hits = [sig for sig in k["key_signals"] if sig.lower() in lower_raw]
        ok = status_ok and band_ok and cap_ok
        if ok:
            passed += 1

        exp_desc = (
            "`qualitative_only`"
            if exp_status == "qualitative_only"
            else f"`{k['min_mark']}–{k['max_mark']}/{k['max_marks']}` (cap ≤{k['hard_cap']})"
        )
        verdict = "PASS" if ok else "FAIL"
        rows_summary.append(
            f"| `{iid}` | {k['paper']} | {k['tier']} | {exp_desc} | {score_display} | `{len(hits)}/{len(k['key_signals'])}` | **{verdict}** |"
        )
        print(
            f"{iid} [{k['tier']:31s}] exp={exp_desc:28s} got={score_display:16s} signals={len(hits)}/{len(k['key_signals'])} -> {verdict}"
        )

    lines.append(f"**Overall Pass Rate:** **`{passed} / {len(items)}` (`{passed/len(items)*100:.1f}%`)**")
    lines.append("")
    lines.append("## Per-Item Scorecard")
    lines.append("")
    lines.append("| ID | Paper | Tier | Expected | Actual (JSON) | Signals | Result |")
    lines.append("| :--- | :--- | :--- | :--- | :--- | :---: | :---: |")
    lines.extend(rows_summary)
    lines.extend(["", "## Score Progression Across Quality Tiers (Rated GS Answers)", ""])
    lines.append("| Tier | Avg Score (%) |")
    lines.append("| :--- | :---: |")
    for tnum in sorted(tier_names):
        vals = tier_pcts.get(tnum, [])
        avg_str = f"**{sum(vals)/len(vals):.1f}%** (n={len(vals)})" if vals else "Qualitative Only (`qualitative_only`)"
        lines.append(f"| {tier_names[tnum]} | {avg_str} |")

    report_text = "\n".join(lines) + "\n"
    REPORT_PATH.write_text(report_text, encoding="utf-8")
    print(f"\nOverall: {passed}/{len(items)} PASS | Report saved to {REPORT_PATH}")
    return report_text


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="gemini-3.5-flash-lite")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--delay", type=float, default=0.3)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    load_dotenv(REPO_ROOT / ".env")
    api_key = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
    if not api_key:
        print("Error: GEMINI_API_KEY not found.", file=sys.stderr)
        return 2

    from google import genai
    from google.genai import types as genai_types

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    system_instruction = load_system_instruction(PROMPT_PATH, KB_DIR)
    items = [json.loads(line) for line in ITEMS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    key_rows = json.loads(KEY_PATH.read_text(encoding="utf-8"))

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
        out_path = RESULTS_DIR / f"{iid}.txt"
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
                if "402" in err or "RESOURCE_EXHAUSTED" in err:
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
    audit_results(items, key_rows, RESULTS_DIR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
