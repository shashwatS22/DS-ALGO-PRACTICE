#!/usr/bin/env python3
"""
Expand test_cases.json and benchmark_config.json to cover all problems.
Run after sync_from_questions.py. Adds placeholder test cases for slugs
missing from test_cases.json using markdown examples.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).parent
QUESTIONS_FILE = BASE / "DSA_Pattern_Questions.md"
TEST_CASES_PATH = BASE / "test_cases.json"
BENCHMARK_CONFIG_PATH = BASE / "benchmark_config.json"

# Import from sync
import sys
sys.path.insert(0, str(BASE))
from sync_from_questions import (
    PATTERNS,
    NAME_TO_SLUG,
    name_to_slug,
    parse_problem_blocks,
    _parse_assignments,
)


def get_all_slugs() -> set[str]:
    """Get all slugs from existing Python files."""
    slugs = set()
    for pf in PATTERNS:
        folder = BASE / "python" / pf
        if folder.exists():
            for f in folder.glob("*.py"):
                slugs.add(f.stem)
    return slugs


def examples_to_test_cases(inp: str, out: str, kind: str = "sample") -> dict:
    """Convert markdown input/output to test_cases.json entry."""
    input_vars = _parse_assignments(inp)
    if not input_vars:
        return None
    return {
        "input": input_vars,
        "expected": out.strip(),
        "kind": kind,
    }


def main():
    test_cases = {}
    if TEST_CASES_PATH.exists():
        test_cases = json.loads(TEST_CASES_PATH.read_text(encoding="utf-8"))

    benchmark_config = {}
    if BENCHMARK_CONFIG_PATH.exists():
        benchmark_config = json.loads(BENCHMARK_CONFIG_PATH.read_text(encoding="utf-8"))

    all_slugs = get_all_slugs()
    parsed = parse_problem_blocks()

    # Build slug -> examples from parsed blocks
    slug_to_examples: dict[str, list[tuple[str, str]]] = {}
    for pattern_num, blocks in parsed.items():
        if pattern_num > len(PATTERNS):
            continue
        for pb in blocks:
            slug = name_to_slug(pb.name)
            if pb.examples:
                slug_to_examples[slug] = pb.examples

    added = 0
    for slug in sorted(all_slugs):
        if slug in test_cases and test_cases[slug]:
            continue
        examples = slug_to_examples.get(slug, [])
        cases = []
        for i, (inp, out) in enumerate(examples[:5]):
            entry = examples_to_test_cases(inp, out, "sample" if i < 3 else "edge")
            if entry:
                cases.append(entry)
        if not cases:
            cases = [{"input": {"n": "1"}, "expected": "0", "kind": "placeholder"}]
        test_cases[slug] = cases
        added += 1

    TEST_CASES_PATH.write_text(
        json.dumps(test_cases, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Updated test_cases.json: {len(test_cases)} slugs ({added} added)")

    # Add benchmark config for more array/string problems using existing templates
    extra_benchmarks = {
        "squares_of_sorted_array": {"type": "array_nums", "template": "nums_only", "ratio": 2.0, "sizes": [1000, 2000, 4000, 8000], "time_limit_ms": 5000},
        "three_sum": {"type": "array_nums", "template": "nums_only", "ratio": 2.0, "sizes": [500, 1000, 2000, 4000], "time_limit_ms": 5000},
        "sort_colors": {"type": "array_nums", "template": "alternating_01", "ratio": 2.0, "sizes": [1000, 2000, 4000, 8000], "time_limit_ms": 5000, "rust_mut_params": ["nums"]},
        "find_min_rotated": {"type": "array_nums", "template": "nums_only", "ratio": 1.0, "sizes": [1000, 2000, 4000, 8000], "time_limit_ms": 5000},
    }
    for slug, cfg in extra_benchmarks.items():
        if slug not in benchmark_config:
            benchmark_config[slug] = cfg
    BENCHMARK_CONFIG_PATH.write_text(
        json.dumps(benchmark_config, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Updated benchmark_config.json: {len(benchmark_config)} slugs")


if __name__ == "__main__":
    main()
