# Merge Sort Inversions

---

### Concept
Merge sort is a stable O(n log n) sort. It naturally exposes **inversions** (pairs where `arr[i] > arr[j]` but `i < j`) during the merge step: whenever a right-half element is placed before a left-half element, the count increases by the number of remaining left-half elements.

---

### Template — Merge Sort

```
fn merge_sort(arr, l, r):
    if l >= r: return

    mid = (l + r) // 2
    merge_sort(arr, l, mid)
    merge_sort(arr, mid+1, r)
    merge(arr, l, mid, r)

fn merge(arr, l, mid, r):
    left  = arr[l..mid+1]
    right = arr[mid+1..r+1]
    i = j = 0
    k = l

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k++] = left[i++]
        else:
            arr[k++] = right[j++]
            // Count inversions: left[i..] are all > right[j]
            inversions += len(left) - i

    while i < len(left): arr[k++] = left[i++]
    while j < len(right): arr[k++] = right[j++]
```

---

### Classic Problems

1. Sort an Array — LC 912
2. Count of Smaller Numbers After Self — LC 315
3. Reverse Pairs — LC 493
4. Count of Range Sum — LC 327
5. Merge K Sorted Lists — LC 23

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Count Range Sum | `count_range_sum.rs` |
| Count Smaller After Self | `count_smaller_after_self.rs` |
| Reverse Pairs | `reverse_pairs.rs` |
| Sort Array | `sort_array.rs` |
