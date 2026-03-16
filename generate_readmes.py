#!/usr/bin/env python3
"""
Generate README.md for each pattern folder with pattern explanation, examples, and dry runs.
"""

import re
from pathlib import Path

BASE = Path(__file__).parent
DSA_FILE = BASE / "DSA_Patterns_Complete.md"

PATTERNS = [
    "01-two-pointers", "02-sliding-window", "03-binary-search", "04-fast-slow-pointers",
    "05-prefix-sum", "06-difference-array", "07-hashing", "08-stack", "09-monotonic-stack",
    "10-queue-deque", "11-monotonic-deque", "12-heap", "13-two-heaps", "14-linked-list",
    "15-trees-dfs", "16-trees-bfs", "17-bst", "18-trie", "19-graphs-bfs", "20-graphs-dfs",
    "21-topological-sort", "22-union-find", "23-dijkstra", "24-bellman-ford", "25-floyd-warshall",
    "26-mst", "27-dp-1d", "28-dp-2d", "29-knapsack-dp", "30-interval-dp", "31-bitmask-dp",
    "32-dp-on-trees", "33-digit-dp", "34-backtracking", "35-greedy", "36-divide-conquer",
    "37-merge-sort-inversions", "38-quickselect", "39-bit-manipulation", "40-segment-tree",
    "41-fenwick-tree", "42-sparse-table", "43-kmp", "44-rabin-karp", "45-z-algorithm",
    "46-manacher", "47-math-number-theory", "48-matrix-traversal", "49-reservoir-sampling",
]

# Dry run examples for each pattern (added when pattern content is extracted)
DRY_RUNS = {
    1: """
### Dry Run: Two Sum II (Converging Pointers)

**Input:** `numbers = [2, 7, 11, 15]`, `target = 9`

| Step | left | right | sum | Action |
|------|------|-------|-----|--------|
| 1 | 0 | 3 | 2+15=17 | 17 > 9, right-- |
| 2 | 0 | 2 | 2+11=13 | 13 > 9, right-- |
| 3 | 0 | 1 | 2+7=9 | Match! Return [1, 2] |

**Result:** [1, 2]
""",
    2: """
### Dry Run: Longest Substring Without Repeating Characters

**Input:** `s = "abcabcbb"`

| right | char | window | seen | max_len |
|-------|------|--------|------|---------|
| 0 | a | "a" | {a} | 1 |
| 1 | b | "ab" | {a,b} | 2 |
| 2 | c | "abc" | {a,b,c} | 3 |
| 3 | a | shrink to "bca" | {b,c,a} | 3 |
| 4 | b | shrink to "cab" | {c,a,b} | 3 |
| 5 | c | shrink to "abc" | {a,b,c} | 3 |
| 6 | b | shrink to "cb" | {c,b} | 3 |
| 7 | b | shrink to "b" | {b} | 3 |

**Result:** 3
""",
    3: """
### Dry Run: Binary Search

**Input:** `nums = [1, 3, 5, 7, 9]`, `target = 5`

| left | right | mid | mid_val | Action |
|------|-------|-----|--------|--------|
| 0 | 4 | 2 | 5 | mid_val == target, return 2 |

**Result:** 2
""",
    4: """
### Dry Run: Linked List Cycle Detection

**List:** 1 → 2 → 3 → 4 → 2 (cycle back to node 2)

| Step | slow | fast | Notes |
|------|------|------|-------|
| 0 | 1 | 1 | Start |
| 1 | 2 | 3 | 3 ≠ 2 |
| 2 | 3 | 2 | 2 ≠ 3 |
| 3 | 4 | 4 | Meet! Cycle exists |
""",
    5: """
### Dry Run: Subarray Sum Equals K

**Input:** `nums = [1, 2, 3]`, `k = 3`

| i | x | prefix_sum | need=prefix-k | seen | count |
|---|---|------------|---------------|------|-------|
| 0 | 1 | 1 | -2 | {0:1}→{0:1,1:1} | 0 |
| 1 | 2 | 3 | 0 | {0:1,1:1}→{0:1,1:1,3:1} | 1 |
| 2 | 3 | 6 | 3 | ... | 2 |

**Result:** 2 (subarrays [1,2] and [3])
""",
    6: """
### Dry Run: Difference Array (Range Addition)

**Input:** `length = 5`, `updates = [[1,3,2], [2,4,3]]`

After updates: diff[1]+=2, diff[4]-=2; diff[2]+=3, diff[5]-=3

| i | diff | running | result |
|---|------|---------|--------|
| 0 | 0 | 0 | 0 |
| 1 | 2 | 2 | 2 |
| 2 | 3 | 5 | 5 |
| 3 | 0 | 5 | 5 |
| 4 | -2 | 3 | 3 |

**Result:** [0, 2, 5, 5, 3]
""",
    7: """
### Dry Run: Two Sum with HashMap

**Input:** `nums = [2, 7, 11, 15]`, `target = 9`

| i | x | complement | seen before | Action |
|---|---|------------|-------------|--------|
| 0 | 2 | 7 | {} | seen[2]=0 |
| 1 | 7 | 2 | {2:0} | 2 in seen! Return [0, 1] |

**Result:** [0, 1]
""",
    8: """
### Dry Run: Valid Parentheses

**Input:** `s = "()[]{}"`

| i | c | stack | Action |
|---|---|-------|--------|
| 0 | ( | [(] | push |
| 1 | ) | [] | match, pop |
| 2 | [ | [[] | push |
| 3 | ] | [] | match, pop |
| 4 | { | [{] | push |
| 5 | } | [] | match, pop |

**Result:** true (stack empty)
""",
    9: """
### Dry Run: Daily Temperatures (Monotonic Stack)

**Input:** `T = [73, 74, 75, 71, 69, 72, 76, 73]`

| i | T[i] | stack | result |
|---|------|-------|--------|
| 0 | 73 | [0] | [0,0,0,0,0,0,0,0] |
| 1 | 74 | [1] | res[0]=1 |
| 2 | 75 | [2] | res[1]=1, res[2]=1 |
| 3 | 71 | [2,3] | - |
| 4 | 69 | [2,3,4] | - |
| 5 | 72 | [2,5] | res[4]=1, res[3]=2 |
| 6 | 76 | [6] | res[5]=1, res[2]=4 |
| 7 | 73 | [6,7] | - |

**Result:** [1, 1, 4, 2, 1, 1, 0, 0]
""",
    12: """
### Dry Run: Kth Largest with Min-Heap (size k)

**Input:** `nums = [3, 2, 1, 5, 6, 4]`, `k = 2`

| Step | x | heap (size≤2) | Action |
|------|---|--------------|--------|
| 0 | 3 | [3] | push |
| 1 | 2 | [2,3] | push |
| 2 | 1 | [2,3] | 1 < 2, skip |
| 3 | 5 | [3,5] | pop 2, push 5 |
| 4 | 6 | [5,6] | pop 3, push 6 |
| 5 | 4 | [5,6] | 4 < 5, skip |

**Result:** 5 (top of heap)
""",
    27: """
### Dry Run: Climbing Stairs (DP 1D)

**Input:** `n = 4`

| i | dp[i] | Formula |
|---|-------|---------|
| 0 | 1 | base |
| 1 | 1 | base |
| 2 | 2 | dp[1]+dp[0] |
| 3 | 3 | dp[2]+dp[1] |
| 4 | 5 | dp[3]+dp[2] |

**Result:** 5 ways
""",
    34: """
### Dry Run: Subsets Backtracking

**Input:** `nums = [1, 2]`

| Step | current | start | Choice | Result |
|------|---------|-------|--------|--------|
| 0 | [] | 0 | - | [[]] |
| 1 | [1] | 1 | add 1 | [[],[1]] |
| 2 | [1,2] | 2 | add 2 | [[],[1],[1,2]] |
| 3 | [1] | 2 | backtrack | - |
| 4 | [2] | 2 | add 2 | [[],[1],[1,2],[2]] |

**Result:** [[], [1], [1,2], [2]]
""",
}


def extract_pattern_section(content: str, pattern_num: int) -> str:
    """Extract content for pattern N from DSA doc (from ## N. to ## N+1. or end)."""
    start_marker = f"## {pattern_num}. "
    next_marker = f"## {pattern_num + 1}. "
    
    start = content.find(start_marker)
    if start == -1:
        return ""
    
    end = content.find(next_marker, start)
    if end == -1:
        end = content.find("## 50. ", start)  # Stop before meta patterns
    if end == -1:
        end = len(content)
    
    section = content[start:end].strip()
    # Remove the ## N. Pattern Name header for cleaner inclusion
    first_newline = section.find("\n")
    if first_newline != -1:
        section = section[first_newline:].strip()
    
    return section


def get_problem_files(pattern_folder: str, lang: str) -> list[tuple[str, str]]:
    """Get list of (display_name, filename) in this pattern folder."""
    ext = ".py" if lang == "python" else ".rs"
    dir_path = BASE / lang / pattern_folder
    if not dir_path.exists():
        return []
    files = []
    for f in sorted(dir_path.glob(f"*{ext}")):
        if f.name == "README.md":
            continue
        display = f.stem.replace("_", " ").title()
        files.append((display, f.name))
    return files


def build_readme(pattern_num: int, pattern_folder: str, section_content: str, lang: str) -> str:
    """Build full README content for a pattern."""
    pattern_name = pattern_folder.replace("-", " ").replace("0", "").replace("1", "").replace("2", "").replace("3", "").replace("4", "").replace("5", "").replace("6", "").replace("7", "").replace("8", "").replace("9", "").strip()
    # Clean up: "two pointers" from "01-two-pointers"
    parts = pattern_folder.split("-")
    pattern_name = " ".join(p for p in parts if p.isalpha()).title()
    
    problems = get_problem_files(pattern_folder, lang)
    dry_run = DRY_RUNS.get(pattern_num, "")
    
    lines = [
        f"# {pattern_name}",
        "",
        "---",
        "",
        section_content,
        "",
    ]
    
    if dry_run:
        lines.extend([dry_run, ""])
    
    if problems:
        lines.extend([
            "---",
            "",
            "## Problems in This Folder",
            "",
            "| Problem | File |",
            "|---------|------|",
        ])
        for display, fn in problems:
            lines.append(f"| {display} | `{fn}` |")
        lines.append("")
    
    return "\n".join(lines)


def main():
    content = DSA_FILE.read_text(encoding="utf-8")
    
    for i, pattern_folder in enumerate(PATTERNS, start=1):
        section = extract_pattern_section(content, i)
        if not section:
            section = f"See [DSA_Patterns_Complete.md](../../DSA_Patterns_Complete.md) for pattern {i}."
        
        for lang in ["rust", "python"]:
            readme = build_readme(i, pattern_folder, section, lang)
            readme_path = BASE / lang / pattern_folder / "README.md"
            readme_path.parent.mkdir(parents=True, exist_ok=True)
            readme_path.write_text(readme, encoding="utf-8")
            print(f"Created {readme_path}")
    
    print("Done!")


if __name__ == "__main__":
    main()
