# Difference Array

---

### Concept
The **dual** of prefix sum. Where prefix sum enables fast range reads, a difference array enables fast range writes (updates). Apply a range update in O(1), then reconstruct the final array via prefix sum in O(n). Ideal when you have many range increments and only need the final state.

### When to Use
- Apply multiple "add X to range [l, r]" operations, then read final values
- Flight booking / seat reservation style problems
- Corporate flight bookings, car pooling
- Painting ranges with colors

---

### Template

```
diff = array of size n+1, all zeros

// Range update: add val to arr[l..r] inclusive
fn update(l, r, val):
    diff[l] += val
    diff[r+1] -= val

// Reconstruct final array
fn reconstruct():
    result = []
    running = 0
    for i in 0..n:
        running += diff[i]
        result.append(running)
    return result
```

---

### Example — Multiple Bookings

```
// Corporate Flight Bookings: n flights, bookings = [[first, last, seats]]
diff = [0] * (n + 1)

for (first, last, seats) in bookings:
    diff[first - 1] += seats
    diff[last] -= seats      // last is 1-indexed so diff[last] = diff[last_0indexed + 1]

// Prefix sum to get answer
answer = running prefix sum of diff[0..n]
```

---

### Complexity

| Operation | Time | Space |
|---|---|---|
| Single range update | O(1) | — |
| Reconstruct final array | O(n) | O(n) |
| m updates then reconstruct | O(m + n) | O(n) |

---

### Classic Problems

1. Range Addition — LC 370
2. Corporate Flight Bookings — LC 1109
3. Car Pooling — LC 1094
4. Brightest Position on Street — LC 2021
5. Minimum Number of K Consecutive Bit Flips — LC 995

---


### Dry Run: Difference Array (Range Addition)

**Input:** `length = 5`, `updates = [[1,3,2], [2,4,3]]`

After updates: diff[1]+=2, diff[4]-=2; diff[2]+=3, diff[5]-=3

| i | diff | running | result |
|---|------|---------|--------|
| 0 | 0 | 0 | 0 |
| 1 | 2 | 2 | 2 |
| 2 | 3 | 5 | 5 |
| 3 | 0 | 5 | 5 |
| 4 | -2 | 3 | 3 |

**Result:** [0, 2, 5, 5, 3]


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Car Pooling | `car_pooling.rs` |
| Corporate Flight Bookings | `corporate_flight_bookings.rs` |
| Min K Consecutive Bit Flips | `min_k_consecutive_bit_flips.rs` |
| Range Addition | `range_addition.rs` |
