"""Automated Gemini API benchmark runner for GEM-EN-01 (v1.1-exam-mode).

Loads gems/en-core-mains/PROMPT.md and all 10 KB files under gems/en-core-mains/kb/
as system instructions, then evaluates items from the external gemini_eval dataset
(without ever touching answer_key.*) and writes resumable per-item outputs.

Usage:
    pip install google-genai
    $env:GEMINI_API_KEY = "your-api-key"
    python eval_runs/gemini_eval_v1_1/run_gemini_api_eval.py --subset stratified13
    python eval_runs/gemini_eval_v1_1/run_gemini_api_eval.py --all
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import sys
import threading
import time
from pathlib import Path

DEFAULT_DATASET_DIR = Path(
    r"C:\Users\Spark\Claude Code\UPSC mains questions and sample\dataset\gemini_eval"
)
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROMPT_PATH = REPO_ROOT / "gems" / "en-core-mains" / "PROMPT.md"
DEFAULT_KB_DIR = REPO_ROOT / "gems" / "en-core-mains" / "kb"
DEFAULT_RESULTS_DIR = Path(__file__).resolve().parent / "results"

STRATIFIED_13 = [
    "item_004",
    "item_002",
    "item_177",
    "item_094",
    "item_015",
    "item_201",
    "item_179",
    "item_054",
    "item_242",
    "item_043",
    "item_008",
    "item_086",
    "item_007",
]


def load_dotenv(env_path: Path) -> None:
    """Load KEY=VALUE pairs from a .env file without overriding shell env vars."""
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
    """Place KB files first and PROMPT.md last for optimal small-model recency."""
    kb_files = sorted(kb_dir.glob("*.md"))
    if not kb_files:
        raise FileNotFoundError(f"No KB markdown files found in {kb_dir}")
    parts = ["# ATTACHED KNOWLEDGE BASE FILES\n"]
    for kb_file in kb_files:
        content = kb_file.read_text(encoding="utf-8").strip()
        parts.append(f"\n## FILE: {kb_file.name}\n{content}\n")
    parts.append("\n\n# EVALUATOR INSTRUCTIONS (FOLLOW STRICTLY)\n")
    parts.append(prompt_path.read_text(encoding="utf-8").strip())
    return "\n".join(parts)


def load_items(items_jsonl: Path) -> list[dict]:
    """Load dataset items from items.jsonl (never reads answer_key.*)."""
    items = []
    with items_jsonl.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                items.append(json.loads(line))
    return items


def select_items(
    items: list[dict],
    subset: str,
    explicit_ids: list[str] | None,
) -> list[dict]:
    """Filter items by explicit IDs, stratified13, or all."""
    by_id = {item["item_id"]: item for item in items}
    if explicit_ids:
        missing = [item_id for item_id in explicit_ids if item_id not in by_id]
        if missing:
            raise ValueError(f"Unknown item IDs: {', '.join(missing)}")
        return [by_id[item_id] for item_id in explicit_ids]
    if subset == "stratified13":
        return [by_id[item_id] for item_id in STRATIFIED_13 if item_id in by_id]
    return items


def evaluate_item(
    client,
    types_mod,
    model: str,
    system_instruction: str,
    dataset_dir: Path,
    item: dict,
    max_retries: int = 4,
) -> str:
    """Send one dataset item (images in order + prompt) to Gemini with retries."""
    contents = []
    for rel_img in item.get("images", []):
        img_path = dataset_dir / rel_img
        if not img_path.exists():
            raise FileNotFoundError(f"Missing image: {img_path}")
        suffix = img_path.suffix.lower()
        mime_type = "image/png" if suffix == ".png" else "image/jpeg"
        contents.append(
            types_mod.Part.from_bytes(
                data=img_path.read_bytes(),
                mime_type=mime_type,
            )
        )
    contents.append(item["prompt"])

    last_err: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            ex = concurrent.futures.ThreadPoolExecutor(max_workers=1)
            fut = ex.submit(
                client.models.generate_content,
                model=model,
                contents=contents,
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
                token in err_msg
                for token in ("402", "RESOURCE_EXHAUSTED", "404", "401", "403", "INVALID_ARGUMENT")
            ):
                break
            if attempt < max_retries:
                wait_s = 2**attempt
                print(f"  [retry {attempt}/{max_retries}] {exc} — waiting {wait_s}s")
                time.sleep(wait_s)
    raise RuntimeError(f"Failed {item['item_id']} after {max_retries} attempts: {last_err}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run GEM-EN-01 v1.1 against gemini_eval.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--subset",
        choices=["stratified13"],
        default="stratified13",
        help="Run the 13-item stratified validation pack (default).",
    )
    group.add_argument(
        "--all",
        action="store_true",
        help="Run all 259 items in items.jsonl.",
    )
    parser.add_argument(
        "--items",
        nargs="+",
        help="Specific item_ids to evaluate (overrides --subset / --all).",
    )
    parser.add_argument(
        "--dataset-dir",
        type=Path,
        default=DEFAULT_DATASET_DIR,
        help="Path to the external gemini_eval folder.",
    )
    parser.add_argument(
        "--results-dir",
        type=Path,
        default=DEFAULT_RESULTS_DIR,
        help="Directory where item_NNN.txt replies will be written.",
    )
    parser.add_argument(
        "--model",
        default="gemini-3.5-flash-lite",
        help="Gemini model name (default: gemini-3.5-flash-lite).",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Seconds to pause between API calls (default: 1.0).",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Number of concurrent worker threads (default: 1).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Re-run items that already have output files in results-dir.",
    )
    return parser.parse_args()


def main() -> int:
    load_dotenv(REPO_ROOT / ".env")
    args = parse_args()
    raw_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or ""
    api_key = raw_key.strip()
    if not api_key or api_key in {"YOUR_API_KEY", "PASTE_YOUR_KEY_HERE"}:
        print(
            f"Error: Set GEMINI_API_KEY in {REPO_ROOT / '.env'} or your environment first.",
            file=sys.stderr,
        )
        return 2

    try:
        from google import genai
        from google.genai import types as genai_types
    except ImportError:
        print(
            "Error: google-genai package is not installed. Run: pip install google-genai",
            file=sys.stderr,
        )
        return 2

    items_jsonl = args.dataset_dir / "items.jsonl"
    if not items_jsonl.exists():
        print(f"Error: items.jsonl not found at {items_jsonl}", file=sys.stderr)
        return 2

    args.results_dir.mkdir(parents=True, exist_ok=True)
    system_instruction = load_system_instruction(DEFAULT_PROMPT_PATH, DEFAULT_KB_DIR)
    all_items = load_items(items_jsonl)
    subset_mode = "all" if args.all else args.subset
    target_items = select_items(all_items, subset_mode, args.items)

    tls = threading.local()

    def _get_client():
        c = getattr(tls, "client", None)
        if c is None:
            c = genai.Client(
                api_key=api_key,
                http_options=genai_types.HttpOptions(timeout=60_000),
            )
            tls.client = c
        return c

    workers = max(1, args.workers)
    completed = 0
    skipped = 0
    failed: list[tuple[str, str]] = []
    lock = threading.Lock()
    stop_event = threading.Event()
    total = len(target_items)

    print(
        f"Running {total} items using model={args.model}, workers={workers} -> {args.results_dir}"
    )

    def _run_one(idx: int, item: dict) -> None:
        nonlocal completed, skipped
        item_id = item["item_id"]
        out_path = args.results_dir / f"{item_id}.txt"
        if out_path.exists() and not args.overwrite:
            with lock:
                skipped += 1
                print(f"[{idx}/{total}] {item_id}: skipped (already exists)")
            return
        if stop_event.is_set():
            return
        with lock:
            print(f"[{idx}/{total}] {item_id}: evaluating...", flush=True)
        try:
            text = evaluate_item(
                client=_get_client(),
                types_mod=genai_types,
                model=args.model,
                system_instruction=system_instruction,
                dataset_dir=args.dataset_dir,
                item=item,
            )
            out_path.write_text(text, encoding="utf-8")
            with lock:
                completed += 1
        except Exception as exc:  # noqa: BLE001
            err_msg = str(exc)
            with lock:
                failed.append((item_id, err_msg))
                print(f"  FAILED {item_id}: {err_msg}", file=sys.stderr)
                if "402" in err_msg or "RESOURCE_EXHAUSTED" in err_msg:
                    if not stop_event.is_set():
                        print(
                            "Billing credits depleted (402 RESOURCE_EXHAUSTED). Top up credits at https://ai.studio/projects and re-run without --overwrite to resume.",
                            file=sys.stderr,
                        )
                    stop_event.set()
        if not stop_event.is_set() and idx < total and args.delay > 0:
            time.sleep(args.delay)

    if workers == 1:
        for idx, item in enumerate(target_items, start=1):
            if stop_event.is_set():
                break
            _run_one(idx, item)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            futures = [
                executor.submit(_run_one, idx, item)
                for idx, item in enumerate(target_items, start=1)
            ]
            for fut in concurrent.futures.as_completed(futures):
                fut.result()

    print(
        f"\nDone. Completed={completed}, Skipped={skipped}, Failed={len(failed)}."
    )
    if failed:
        for item_id, err in failed:
            print(f"  - {item_id}: {err}", file=sys.stderr)
    print(
        f'Next step: python "{args.dataset_dir / "compare_results.py"}" "{args.results_dir}"'
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
