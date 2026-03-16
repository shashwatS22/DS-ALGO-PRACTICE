# Monotonic Deque

---

### Concept
A deque that maintains elements in decreasing (or increasing) order. The front is always the max (or min) of the current window. Old elements falling out of the window are removed from the front; elements that can never be the maximum are removed from the back.

### Template — Sliding Window Maximum

```
from collections import deque

dq = deque()   // indices; values in dq are decreasing
result = []

for i in 0..n:
    // Remove elements outside window
    while dq and dq[0] <= i - k:
        dq.popleft()

    // Maintain decreasing order (remove smaller elements from back)
    while dq and arr[dq[-1]] <= arr[i]:
        dq.pop()

    dq.append(i)

    // Window is fully formed
    if i >= k - 1:
        result.append(arr[dq[0]])

return result
```

For **sliding window minimum**: flip the comparison to maintain increasing order.

---

### Classic Problems

1. Sliding Window Maximum — LC 239
2. Jump Game VI — LC 1696
3. Maximum Score of a Good Subarray — LC 1793
4. Longest Continuous Subarray With Absolute Diff ≤ Limit — LC 1438
5. Count Subarrays with Score Less Than K — LC 2302

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Jump Game Vi | `jump_game_vi.py` |
| Longest Continuous Subarray | `longest_continuous_subarray.py` |
| Sliding Window Maximum | `sliding_window_maximum.py` |
