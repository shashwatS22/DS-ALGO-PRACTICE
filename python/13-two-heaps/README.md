# Two Heaps

---

### Concept
Split a dataset into two halves: a **max-heap for the lower half** and a **min-heap for the upper half**. Maintain balance so that sizes differ by at most 1. The median is either the top of the max-heap, or the average of both tops.

### When to Use
- Find median of a data stream
- Sliding window median
- Any problem requiring the "middle" dynamically

---

### Template — Find Median from Data Stream

```
lo = []   // max-heap for lower half (negate for Python)
hi = []   // min-heap for upper half

fn add(num):
    heapq.heappush(lo, -num)   // always add to max-heap first
    heapq.heappush(hi, -heapq.heappop(lo))   // balance: move max of lo to hi

    if len(hi) > len(lo):      // ensure lo has equal or one more element
        heapq.heappush(lo, -heapq.heappop(hi))

fn get_median():
    if len(lo) > len(hi):
        return -lo[0]
    return (-lo[0] + hi[0]) / 2.0
```

---

### Classic Problems

1. Find Median from Data Stream — LC 295
2. Sliding Window Median — LC 480

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Find Median Data Stream | `find_median_data_stream.py` |
| Find Median From Stream | `find_median_from_stream.py` |
| Sliding Window Median | `sliding_window_median.py` |
