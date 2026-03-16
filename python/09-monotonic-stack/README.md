# Monotonic Stack

---

### Concept
A stack that maintains elements in **strictly increasing or decreasing order**. When a new element violates the order, pop until the invariant is restored. Each element is pushed and popped at most once — so the total time is O(n) even though there's a nested loop.

**Increasing stack (bottom to top):** pop when `arr[i] > stack.top()`. Useful for next greater element.
**Decreasing stack (bottom to top):** pop when `arr[i] < stack.top()`. Useful for next smaller element.

### When to Use
- Next greater element (to the right)
- Previous smaller element (to the left)
- Largest rectangle in histogram
- Sum of subarray minimums
- Maximum width ramp
- Stock span problem

**Trigger keywords:** "next greater", "previous smaller", "stock span", "largest rectangle"

---

### Template A — Next Greater Element (to the right)

```
result = [-1] * n
stack = []   // indices, values are decreasing (monotonic decreasing)

for i in 0..n:
    while stack and arr[stack[-1]] < arr[i]:
        idx = stack.pop()
        result[idx] = arr[i]   // arr[i] is next greater for idx
    stack.append(i)

// remaining indices in stack have no next greater element (result stays -1)
return result
```

---

### Template B — Previous Smaller Element (to the left)

```
result = [-1] * n
stack = []   // indices, values are increasing (monotonic increasing)

for i in 0..n:
    while stack and arr[stack[-1]] >= arr[i]:
        stack.pop()
    result[i] = stack[-1] if stack else -1   // top is previous smaller
    stack.append(i)

return result
```

---

### Template C — Largest Rectangle in Histogram

Key insight: for each bar, find the left and right boundaries where the bar is the minimum. Use a monotonic increasing stack.

```
stack = []   // indices of increasing heights
max_area = 0
heights = heights + [0]   // sentinel to flush stack at end

for i in 0..len(heights):
    while stack and heights[stack[-1]] > heights[i]:
        h = heights[stack.pop()]
        w = i if not stack else i - stack[-1] - 1
        max_area = max(max_area, h * w)
    stack.append(i)

return max_area
```

---

### Template D — Sum of Subarray Minimums

For each element, find how many subarrays it is the minimum of = (elements to left before smaller) × (elements to right before smaller or equal).

```
// Precompute left[i] = distance to previous less element
// Precompute right[i] = distance to next less or equal element
// Contribution of arr[i] = arr[i] * left[i] * right[i]

stack = []
left = [0] * n
for i in 0..n:
    while stack and arr[stack[-1]] >= arr[i]: stack.pop()
    left[i] = i - stack[-1] if stack else i + 1
    stack.append(i)

stack = []
right = [0] * n
for i in n-1..-1:
    while stack and arr[stack[-1]] > arr[i]: stack.pop()
    right[i] = stack[-1] - i if stack else n - i
    stack.append(i)

return sum(arr[i] * left[i] * right[i] for i in 0..n) % MOD
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Next greater element | O(n) | O(n) |
| Previous smaller element | O(n) | O(n) |
| Largest rectangle in histogram | O(n) | O(n) |
| Sum of subarray minimums | O(n) | O(n) |
| Trapping rain water (stack) | O(n) | O(n) |

---

### Classic Problems

1. Daily Temperatures — LC 739
2. Next Greater Element I — LC 496
3. Next Greater Element II (circular) — LC 503
4. Largest Rectangle in Histogram — LC 84
5. Maximal Rectangle — LC 85
6. Sum of Subarray Minimums — LC 907
7. Maximum Width Ramp — LC 962
8. Online Stock Span — LC 901
9. 132 Pattern — LC 456
10. Trapping Rain Water — LC 42 (stack approach)

### Common Mistakes

- Confusing increasing vs decreasing monotonicity
- Circular array: run the loop 2n times, or use modulo indexing
- Forgetting the sentinel (appending 0 to heights array in histogram problems)

---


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


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Daily Temperatures | `daily_temperatures.py` |
| Largest Rectangle Histogram | `largest_rectangle_histogram.py` |
| Maximal Rectangle | `maximal_rectangle.py` |
| Next Greater Element I | `next_greater_element_i.py` |
| Online Stock Span | `online_stock_span.py` |
| Pattern 132 | `pattern_132.py` |
| Sum Subarray Minimums | `sum_subarray_minimums.py` |
