# Heap

---

### Concept
A binary heap maintains the minimum (min-heap) or maximum (max-heap) at the top. O(log n) insert and remove-top. Python's `heapq` is a min-heap by default; negate values to simulate a max-heap. Essential for "K best" problems and streaming algorithms.

### When to Use
- K largest / K smallest / K most frequent
- Merge K sorted lists/arrays
- Scheduling by priority
- Dijkstra's shortest path
- Median from data stream (with two heaps)

**Trigger keywords:** "K largest", "K closest", "K most frequent", "merge K sorted", "heap"

---

### Template A — K Largest Elements (min-heap of size K)

```
heap = []   // min-heap of size K

for x in arr:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)   // evict smallest

return heap   // all K largest elements
// heap[0] is the Kth largest
```

---

### Template B — K Smallest Elements (max-heap of size K)

```
heap = []   // max-heap (negate values) of size K

for x in arr:
    heapq.heappush(heap, -x)
    if len(heap) > k:
        heapq.heappop(heap)   // evict largest (most negative)

return [-x for x in heap]   // K smallest
```

---

### Template C — Top K Frequent Elements

```
freq = Counter(arr)
// Use min-heap of size K on frequency
heap = []
for val, cnt in freq.items():
    heapq.heappush(heap, (cnt, val))
    if len(heap) > k:
        heapq.heappop(heap)

return [val for cnt, val in heap]
```

Or use **bucket sort** for O(n): bucket index = frequency, collect from highest bucket down.

---

### Template D — Merge K Sorted Lists

```
heap = []

for i, lst in enumerate(lists):
    if lst:
        heapq.heappush(heap, (lst.val, i, lst))

dummy = ListNode(0)
curr = dummy

while heap:
    val, i, node = heapq.heappop(heap)
    curr.next = node
    curr = curr.next
    if node.next:
        heapq.heappush(heap, (node.next.val, i, node.next))

return dummy.next
```

---

### Complexity

| Operation | Time | Space |
|---|---|---|
| Push / pop | O(log n) | — |
| Build heap from array | O(n) | O(n) |
| K largest (heap size K) | O(n log k) | O(k) |
| K most frequent | O(n log k) | O(n) |
| Merge K lists (n nodes total) | O(n log k) | O(k) |

---

### Classic Problems

1. Kth Largest Element in Array — LC 215
2. Top K Frequent Elements — LC 347
3. K Closest Points to Origin — LC 973
4. Merge K Sorted Lists — LC 23
5. Kth Smallest Element in Sorted Matrix — LC 378
6. Find K Pairs with Smallest Sums — LC 373
7. Task Scheduler — LC 621
8. Reorganize String — LC 767
9. Find Median from Data Stream — LC 295
10. IPO (maximize capital) — LC 502
11. Minimum Cost to Connect Sticks — LC 1167

### Common Mistakes

- Python max-heap: negate values since `heapq` is min-heap only
- Heap of tuples: comparison falls through to second element; add unique index as tiebreaker
- For K largest: use min-heap of size K (not max-heap of all elements)

---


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


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Find Median Data Stream | `find_median_data_stream.py` |
| Ipo | `ipo.py` |
| K Closest Points | `k_closest_points.py` |
| Kth Largest | `kth_largest.py` |
| Merge K Sorted Lists | `merge_k_sorted_lists.py` |
| Task Scheduler | `task_scheduler.py` |
| Top K Frequent | `top_k_frequent.py` |
