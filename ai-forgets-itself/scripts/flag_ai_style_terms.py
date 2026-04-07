#!/usr/bin/env python3
"""Flag clustered AI-style phrases and rhythm heuristics in a draft.

This script is intentionally heuristic. It does not predict an AIGC score.
It simply highlights recurring wording patterns that often make a paragraph
feel generic, overly templated, or excessively smooth.
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import re
import locale
import sys
from collections import Counter
from typing import Dict, List


PHRASE_GROUPS: Dict[str, List[str]] = {
    "transitions_en": [
        "additionally",
        "moreover",
        "furthermore",
        "notably",
        "however",
        "ultimately",
        "meanwhile",
    ],
    "transitions_zh": [
        "此外",
        "进一步而言",
        "与此同时",
        "值得注意的是",
        "总的来说",
        "综上所述",
        "由此可见",
    ],
    "inflated_en": [
        "crucial",
        "comprehensive",
        "remarkable",
        "innovative",
        "nuanced",
        "transformative",
        "pivotal",
    ],
    "inflated_zh": [
        "至关重要",
        "全面",
        "深刻",
        "显著",
        "创新性",
        "多维",
        "系统性",
    ],
    "stock_verbs_en": [
        "delve",
        "underscore",
        "highlight",
        "enhance",
        "utilize",
        "leverage",
        "facilitate",
    ],
    "stock_verbs_zh": [
        "深入探讨",
        "凸显",
        "强调",
        "提升",
        "赋能",
        "推动",
        "利用",
    ],
    "formulaic_openings_zh": [
        "随着",
        "在.*背景下",
        "伴随着",
        "当前学界普遍认为",
    ],
}

SENTENCE_STARTERS = [
    "此外",
    "同时",
    "进一步",
    "值得注意的是",
    "总的来说",
    "综上所述",
    "however",
    "additionally",
    "moreover",
    "notably",
    "ultimately",
]


def read_text(path: str | None) -> str:
    encodings = ["utf-8-sig", "utf-8", "gb18030", locale.getpreferredencoding(False)]
    if path:
        data = pathlib.Path(path).read_bytes()
    else:
        data = sys.stdin.buffer.read()

    for encoding in encodings:
        if not encoding:
            continue
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def count_simple_phrases(text: str) -> Dict[str, Counter]:
    lower_text = text.lower()
    counters: Dict[str, Counter] = {}
    for group, phrases in PHRASE_GROUPS.items():
        counter = Counter()
        for phrase in phrases:
            if ".*" in phrase:
                matches = re.findall(phrase, text)
            elif any("\u4e00" <= ch <= "\u9fff" for ch in phrase):
                matches = re.findall(re.escape(phrase), text)
            else:
                matches = re.findall(r"\b" + re.escape(phrase.lower()) + r"\b", lower_text)
            if matches:
                counter[phrase] = len(matches)
        counters[group] = counter
    return counters


def split_sentences(text: str) -> List[str]:
    parts = re.split(r"[。！？!?;\n]+", text)
    return [part.strip() for part in parts if part.strip()]


def sentence_lengths(sentences: List[str]) -> Dict[str, float]:
    lengths = [len(sentence) for sentence in sentences]
    if not lengths:
        return {"count": 0, "mean": 0.0, "stdev": 0.0}
    mean = sum(lengths) / len(lengths)
    variance = sum((value - mean) ** 2 for value in lengths) / len(lengths)
    return {"count": len(lengths), "mean": round(mean, 2), "stdev": round(math.sqrt(variance), 2)}


def repeated_sentence_openings(sentences: List[str]) -> Counter:
    openings = Counter()
    for sentence in sentences:
        lowered = sentence.lower()
        for starter in SENTENCE_STARTERS:
            if lowered.startswith(starter.lower()):
                openings[starter] += 1
                break
    return openings


def build_report(text: str) -> Dict[str, object]:
    counters = count_simple_phrases(text)
    sentences = split_sentences(text)
    rhythm = sentence_lengths(sentences)
    openings = repeated_sentence_openings(sentences)

    warnings = []
    total_hits = sum(sum(counter.values()) for counter in counters.values())
    if total_hits >= 6:
        warnings.append("Multiple high-risk phrase clusters detected.")
    if rhythm["count"] >= 6 and rhythm["stdev"] <= 8:
        warnings.append("Sentence lengths are unusually even; rhythm may feel over-smoothed.")
    if sum(openings.values()) >= 3:
        warnings.append("Several sentences begin with stock transition markers.")

    return {
        "hits_by_group": {group: dict(counter) for group, counter in counters.items() if counter},
        "sentence_rhythm": rhythm,
        "repeated_openings": dict(openings),
        "warnings": warnings,
    }


def print_text_report(report: Dict[str, object]) -> None:
    hits = report["hits_by_group"]
    rhythm = report["sentence_rhythm"]
    openings = report["repeated_openings"]
    warnings = report["warnings"]

    print("AI-style heuristic scan")
    print("=======================")
    print(f"Sentences: {rhythm['count']}")
    print(f"Mean sentence length: {rhythm['mean']}")
    print(f"Sentence-length stdev: {rhythm['stdev']}")

    if hits:
        print("\nFlagged phrase groups:")
        for group, phrases in hits.items():
            joined = ", ".join(f"{phrase} x{count}" for phrase, count in phrases.items())
            print(f"- {group}: {joined}")
    else:
        print("\nNo tracked phrase clusters were found.")

    if openings:
        joined = ", ".join(f"{phrase} x{count}" for phrase, count in openings.items())
        print(f"\nRepeated sentence openings: {joined}")

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"- {warning}")
    else:
        print("\nWarnings: none")

    print("\nInterpret the result as a style prompt, not as an authorship detector.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Flag clustered AI-style phrases in a draft.")
    parser.add_argument("path", nargs="?", help="Optional text file to scan. Reads stdin when omitted.")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of plain text.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    text = read_text(args.path)
    if not text.strip():
        print("No text provided.", file=sys.stderr)
        return 1

    report = build_report(text)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_text_report(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
