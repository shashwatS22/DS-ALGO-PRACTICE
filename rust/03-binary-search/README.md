# Binary Search

---

### Concept
Each iteration eliminates half the search space. Can be applied to any problem with a **monotonic predicate**: if `f(x)` is `false` for `x < threshold` and `true` for `x ≥ threshold`, binary search finds the threshold in O(log n). This goes far beyond sorted arrays.

### When to Use
- Sorted array: find exact value, first/last occurrence, insertion point
- "Find the minimum value that satisfies condition X"
- "Minimize the maximum" / "maximize the minimum"
- Any feasibility problem where larger input is always at least as feasible as smaller

**Trigger keywords:** "sorted", "rotated sorted", "kth smallest", "minimum speed/days/capacity", "binary search on answer"

---

### Template A — Exact Search

```
left = 0
right = n - 1

while left <= right:
    mid = left + (right - left) / 2   // avoid overflow

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

return -1
```

---

### Template B — Lower Bound (first index where arr[i] >= target)

```
left = 0
right = n   // note: right = n, not n-1

while left < right:   // note: strict less than
    mid = left + (right - left) / 2

    if arr[mid] < target:
        left = mid + 1
    else:
        right = mid   // keep mid as candidate

return left   // first position >= target
              // if left == n: all elements < target
```

---

### Template C — Upper Bound (last index where arr[i] <= target)

```
left = 0
right = n

while left < right:
    mid = left + (right - left) / 2

    if arr[mid] <= target:
        left = mid + 1
    else:
        right = mid

return left - 1   // last position <= target
```

---

### Template D — Binary Search on Answer

Use when searching for the **minimum feasible value** in a range.

```
left = minimum_possible_answer
right = maximum_possible_answer

while left < right:
    mid = left + (right - left) / 2

    if is_feasible(mid):
        right = mid       // mid might be the answer; search left half
    else:
        left = mid + 1    // mid too small; search right half

return left
```

**Feasibility function examples:**
- Koko Eating Bananas: `can eat all piles in H hours at speed mid?`
- Ship packages: `can ship all packages in D days with capacity mid?`
- Split array: `can split into m subarrays each with sum ≤ mid?`

---

### Rotated Sorted Array

```
left = 0, right = n - 1

while left <= right:
    mid = left + (right - left) / 2
    if arr[mid] == target: return mid

    // Determine which half is sorted
    if arr[left] <= arr[mid]:        // left half sorted
        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:                            // right half sorted
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

return -1
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Standard binary search | O(log n) | O(1) |
| Lower / upper bound | O(log n) | O(1) |
| Binary search on answer | O(log(range) × check) | O(1) |
| Search rotated sorted array | O(log n) | O(1) |
| Median of two sorted arrays | O(log(min(m,n))) | O(1) |

---

### Classic Problems

1. Binary Search — LC 704
2. Search in Rotated Sorted Array — LC 33
3. Find Minimum in Rotated Sorted Array — LC 153
4. Find First and Last Position — LC 34
5. Search a 2D Matrix — LC 74
6. Search a 2D Matrix II — LC 240
7. Find Peak Element — LC 162
8. Koko Eating Bananas — LC 875
9. Capacity To Ship Packages — LC 1011
10. Split Array Largest Sum — LC 410
11. Minimum Number of Days to Make Bouquets — LC 1482
12. Median of Two Sorted Arrays — LC 4
13. Find K-th Smallest Pair Distance — LC 719

### Common Mistakes

- Integer overflow: always `mid = left + (right - left) / 2`
- Wrong loop condition: `<=` for exact search, `<` for bound search
- Wrong boundary update: forgetting `right = mid` (not `mid - 1`) in lower bound
- Feasibility function direction: ensure `feasible` means "this value is acceptable"

---


### Dry Run: Binary Search

**Input:** `nums = [1, 3, 5, 7, 9]`, `target = 5`

| left | right | mid | mid_val | Action |
|------|-------|-----|--------|--------|
| 0 | 4 | 2 | 5 | mid_val == target, return 2 |

**Result:** 2


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Binary Search | `binary_search.rs` |
| Capacity Ship Packages | `capacity_ship_packages.rs` |
| Find First Last Position | `find_first_last_position.rs` |
| Find Min Rotated | `find_min_rotated.rs` |
| First Bad Version | `first_bad_version.rs` |
| Koko Eating Bananas | `koko_eating_bananas.rs` |
| Median Two Sorted Arrays | `median_two_sorted_arrays.rs` |
| Search In Rotated Sorted Array | `search_in_rotated_sorted_array.rs` |
| Search Rotated Array | `search_rotated_array.rs` |
| Split Array Largest Sum | `split_array_largest_sum.rs` |
