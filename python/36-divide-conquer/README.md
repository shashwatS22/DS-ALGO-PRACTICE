# Divide Conquer

---

### Concept
Split the problem into independent subproblems, solve each recursively, and combine. Unlike DP (overlapping subproblems), D&C subproblems are independent. Most sorting algorithms use D&C.

### When to Use
- Sorting (merge sort, quicksort)
- Closest pair of points
- Fast multiplication (Karatsuba)
- Problems that naturally split into halves
- Matrix exponentiation

---

### Template

```
fn solve(problem):
    if base_case(problem):
        return base_answer

    // Divide
    left_part, right_part = split(problem)

    // Conquer
    left_result  = solve(left_part)
    right_result = solve(right_part)

    // Combine
    return combine(left_result, right_result)
```

---

### Classic Problems

1. Sort an Array (merge sort) — LC 912
2. Kth Largest Element (quickselect variant) — LC 215
3. Count of Range Sum — LC 327
4. Reverse Pairs — LC 493
5. Beautiful Array — LC 932
6. Construct Quad Tree — LC 427
7. Count of Smaller Numbers After Self — LC 315

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Construct Quad Tree | `construct_quad_tree.py` |
| Count Range Sum | `count_range_sum.py` |
| Maximum Subarray | `maximum_subarray.py` |
| Reverse Pairs | `reverse_pairs.py` |
| Sort Array | `sort_array.py` |
