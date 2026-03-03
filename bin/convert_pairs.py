#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Convert all_pairs.json to JSONL format for Vulyk task loading.

Reads JSON array from stdin, filters out entries where the English text
contains more than one sentence (determined by period count after removing
consecutive periods like .. or ...), shuffles the results, and writes
them out as JSONL — either to stdout (single batch) or split into
numbered batch files in an output directory.

Usage:
    # Single file to stdout:
    python bin/convert_pairs.py < leaderboard/all_pairs.json > tasks.jsonl

    # Split into batches of 100, shuffled:
    python bin/convert_pairs.py --batch-size 100 --output-dir batches < leaderboard/all_pairs.json

    # Custom seed for reproducible shuffle:
    python bin/convert_pairs.py --batch-size 100 --output-dir batches --seed 42 < leaderboard/all_pairs.json
"""

import argparse
import json
import math
import os
import random
import re
import sys


def count_sentence_periods(text: str) -> int:
    """Count periods that are sentence-ending (not part of ellipsis etc.)."""
    cleaned = re.sub(r'\.{2,}', '', text)
    return cleaned.count('.')


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert all_pairs.json to JSONL batches for Vulyk."
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=0,
        help="Number of tasks per batch file. 0 means single output to stdout (default: 0).",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="",
        help="Directory for batch files. Required when --batch-size > 0.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for reproducible shuffle (default: random).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.batch_size > 0 and not args.output_dir:
        print("Error: --output-dir is required when --batch-size is set.", file=sys.stderr)
        sys.exit(1)

    data = json.load(sys.stdin)

    records = []
    skipped = 0

    for entry in data:
        english = entry.get("english", "")
        period_count = count_sentence_periods(english)

        if period_count > 1:
            skipped += 1
            print(
                f"SKIP (periods={period_count}): {english[:80]}...",
                file=sys.stderr,
            )
            continue

        records.append({
            "english": entry["english"],
            "left_system": entry["left_system"],
            "right_system": entry["right_system"],
            "left_translation": entry["left_translation"],
            "right_translation": entry["right_translation"],
        })

    random.seed(args.seed)
    random.shuffle(records)

    if args.batch_size <= 0:
        # Single output to stdout
        for record in records:
            print(json.dumps(record, ensure_ascii=False))
    else:
        os.makedirs(args.output_dir, exist_ok=True)
        num_batches = math.ceil(len(records) / args.batch_size)
        pad_width = len(str(num_batches))

        for batch_idx in range(num_batches):
            start = batch_idx * args.batch_size
            end = start + args.batch_size
            batch = records[start:end]

            filename = f"batch_{str(batch_idx + 1).zfill(pad_width)}.jsonl"
            filepath = os.path.join(args.output_dir, filename)

            with open(filepath, "w", encoding="utf-8") as f:
                for record in batch:
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")

            print(f"Wrote {len(batch)} tasks to {filepath}", file=sys.stderr)

    print(
        f"\nTotal: {len(data)}, Written: {len(records)}, Skipped: {skipped}, "
        f"Batches: {max(1, math.ceil(len(records) / args.batch_size)) if args.batch_size > 0 else 1}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
