# DSA Practice Repository

Data Structures & Algorithms practice in **Rust** and **Python**, organized by pattern. Each pattern folder contains 3–6 LeetCode-style problems for learning that pattern (easy to hard).

## Structure

```
dsAlgo/
├── DSA_Patterns_Complete.md   # Full pattern reference
├── rust/                      # Rust solutions
│   ├── 01-two-pointers/
│   ├── 02-sliding-window/
│   └── ... (49 patterns)
└── python/                    # Python solutions
    ├── 01-two-pointers/
    ├── 02-sliding-window/
    └── ... (49 patterns)
```

## Patterns (49 total)

| # | Pattern | # | Pattern |
|---|---------|---|---------|
| 1 | Two Pointers | 26 | Minimum Spanning Tree |
| 2 | Sliding Window | 27 | DP 1D |
| 3 | Binary Search | 28 | DP 2D |
| 4 | Fast & Slow Pointers | 29 | Knapsack DP |
| 5 | Prefix Sum | 30 | Interval DP |
| 6 | Difference Array | 31 | Bitmask DP |
| 7 | Hashing | 32 | DP on Trees |
| 8 | Stack | 33 | Digit DP |
| 9 | Monotonic Stack | 34 | Backtracking |
| 10 | Queue & Deque | 35 | Greedy |
| 11 | Monotonic Deque | 36 | Divide and Conquer |
| 12 | Heap | 37 | Merge Sort & Inversions |
| 13 | Two Heaps | 38 | Quickselect |
| 14 | Linked List | 39 | Bit Manipulation |
| 15 | Trees DFS | 40 | Segment Tree |
| 16 | Trees BFS | 41 | Fenwick Tree |
| 17 | BST | 42 | Sparse Table |
| 18 | Trie | 43 | KMP |
| 19 | Graphs BFS | 44 | Rabin-Karp |
| 20 | Graphs DFS | 45 | Z-Algorithm |
| 21 | Topological Sort | 46 | Manacher |
| 22 | Union-Find | 47 | Math & Number Theory |
| 23 | Dijkstra | 48 | Matrix Traversal |
| 24 | Bellman-Ford | 49 | Reservoir Sampling |
| 25 | Floyd-Warshall | | |

## File Format

Each problem file includes:

- Problem name and LeetCode number
- Link to LeetCode
- Description and constraints
- Solution skeleton (`pass` in Python, `todo!()` in Rust)

## Usage

**Python:**
```bash
python python/01-two-pointers/two_sum_ii.py
```

**Rust:**
```bash
cd rust/01-two-pointers && rustc two_sum_ii.rs
```

Refer to [DSA_Patterns_Complete.md](DSA_Patterns_Complete.md) for pattern templates and classic problems.
