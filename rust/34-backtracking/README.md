# Backtracking

---

### Concept
Build a solution incrementally. At each step, choose from valid options; if you reach an invalid state, **undo** the last choice (backtrack) and try the next option. Backtracking explores a decision tree and returns all valid leaves.

### When to Use
- Find ALL solutions (not just one)
- Generate all subsets, permutations, or combinations
- Constraint satisfaction (Sudoku, N-Queens)
- Word search on grids

**Trigger keywords:** "all possible", "generate all", "combinations", "permutations", "find all paths"

---

### Template — General Backtracking

```
result = []

def backtrack(state, start_or_choices):
    if is_complete(state):
        result.append(copy of state)
        return

    for choice in get_choices(start_or_choices):
        if is_valid(state, choice):
            make_choice(state, choice)
            backtrack(state, updated_choices)
            undo_choice(state, choice)   // BACKTRACK

backtrack(initial_state, initial_choices)
return result
```

---

### Template — Subsets (no duplicates)

```
result = []

def backtrack(start, current):
    result.append(list(current))   // every state is a valid subset
    for i in range(start, n):
        current.append(nums[i])
        backtrack(i + 1, current)
        current.pop()

backtrack(0, [])
```

---

### Template — Subsets II (with duplicates — skip same-level duplicates)

```
sort(nums)

def backtrack(start, current):
    result.append(list(current))
    for i in range(start, n):
        if i > start and nums[i] == nums[i-1]: continue   // SKIP DUPLICATE
        current.append(nums[i])
        backtrack(i + 1, current)
        current.pop()
```

---

### Template — Permutations

```
result = []
used = [false] * n
sort(nums)   // sort for duplicate handling

def backtrack(current):
    if len(current) == n:
        result.append(list(current))
        return
    for i in range(n):
        if used[i]: continue
        if i > 0 and nums[i] == nums[i-1] and not used[i-1]: continue  // skip dup
        used[i] = true
        current.append(nums[i])
        backtrack(current)
        current.pop()
        used[i] = false
```

---

### Template — Combination Sum (reuse allowed)

```
result = []

def backtrack(start, current, remaining):
    if remaining == 0:
        result.append(list(current))
        return
    if remaining < 0: return
    for i in range(start, n):
        current.append(candidates[i])
        backtrack(i, current, remaining - candidates[i])  // i, not i+1 (reuse)
        current.pop()
```

---

### Template — N-Queens

```
board = ['.' * n for _ in range(n)]
result = []

def backtrack(row):
    if row == n:
        result.append(list(board))
        return
    for col in range(n):
        if is_safe(row, col):
            place_queen(row, col)
            backtrack(row + 1)
            remove_queen(row, col)

def is_safe(row, col):
    // Check column, both diagonals
    for r in range(row):
        if board[r][col] == 'Q': return false
        if board[r][col - (row-r)] == 'Q': return false  // check bounds
        if board[r][col + (row-r)] == 'Q': return false  // check bounds
    return true
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Subsets | O(n × 2ⁿ) | O(n) |
| Permutations | O(n × n!) | O(n) |
| Combination Sum | O(n^(t/m)) where t=target, m=min coin | O(t/m) |
| N-Queens | O(n!) | O(n) |
| Sudoku Solver | O(9^81) worst, much less with pruning | O(81) |

---

### Classic Problems

1. Subsets — LC 78
2. Subsets II — LC 90
3. Permutations — LC 46
4. Permutations II — LC 47
5. Combination Sum — LC 39
6. Combination Sum II — LC 40
7. Combination Sum III — LC 216
8. Letter Combinations of Phone Number — LC 17
9. N-Queens — LC 51
10. Sudoku Solver — LC 37
11. Word Search — LC 79
12. Palindrome Partitioning — LC 131
13. Generate Parentheses — LC 22
14. Restore IP Addresses — LC 93

### Common Mistakes

- Forgetting to sort for duplicate handling
- Using `i > 0` instead of `i > start` to skip duplicates (affects subsets vs permutations differently)
- Mutating state without undoing it (not copying lists properly)

---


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


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Combination Sum | `combination_sum.rs` |
| Combinations | `combinations.rs` |
| Generate Parentheses | `generate_parentheses.rs` |
| Letter Combinations | `letter_combinations.rs` |
| N Queens | `n_queens.rs` |
| Palindrome Partitioning | `palindrome_partitioning.rs` |
| Permutations | `permutations.rs` |
| Subsets | `subsets.rs` |
| Subsets Ii | `subsets_ii.rs` |
| Sudoku Solver | `sudoku_solver.rs` |
| Word Search | `word_search.rs` |
