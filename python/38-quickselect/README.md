# Quickselect

---

### Concept
Find the Kth smallest (or largest) element in average O(n) time without fully sorting. Like quicksort, partition around a pivot; only recurse into the partition that contains the Kth element. Average O(n), worst case O(n²) (mitigated by random pivot).

---

### Template

```
fn quickselect(nums, k):
    // Find kth smallest (0-indexed: k=0 is minimum)
    fn partition(left, right):
        pivot = nums[right]
        p = left
        for i in range(left, right):
            if nums[i] <= pivot:
                swap(nums[i], nums[p])
                p++
        swap(nums[p], nums[right])
        return p

    left, right = 0, len(nums) - 1
    while left < right:
        pivot_idx = partition(left, right)
        if pivot_idx == k:
            break
        elif pivot_idx < k:
            left = pivot_idx + 1
        else:
            right = pivot_idx - 1

    return nums[k]
```

---

### Classic Problems

1. Kth Largest Element in Array — LC 215
2. K Closest Points to Origin — LC 973
3. Top K Frequent Elements — LC 347
4. Find K-th Largest in Stream — LC 703

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| K Closest Points | `k_closest_points.py` |
| Kth Largest | `kth_largest.py` |
| Kth Smallest Sorted Matrix | `kth_smallest_sorted_matrix.py` |
