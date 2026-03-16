# Two Pointers

---

### Concept
Two indices scan through data simultaneously. Either from **opposite ends converging inward**, or **both from the left at different speeds**. Reduces nested loop O(n²) solutions to O(n) by leveraging sorted order or structural invariants.

### When to Use
- Sorted array: find pair/triplet with a given sum
- Remove duplicates or elements in-place
- Palindrome check on a string/array
- Merging two sorted arrays
- Partitioning (Dutch national flag, quicksort partition)

**Trigger keywords:** "sorted array", "find pair with sum X", "in-place removal", "palindrome", "two sum"

---

### Template A — Converging (Opposite Ends)

Both pointers start at ends and move toward the center. Stop when they meet.

```
left = 0
right = n - 1

while left < right:
    current = condition(arr[left], arr[right])

    if current == target:
        record answer
        left++
        right--
        // skip duplicates if needed:
        while left < right and arr[left] == arr[left-1]: left++
        while left < right and arr[right] == arr[right+1]: right--

    elif current < target:
        left++   // need larger value

    else:
        right--  // need smaller value
```

**Use for:** Two Sum (sorted), Three Sum, Four Sum, Container With Most Water

---

### Template B — Same Direction (Fast/Slow Write Pointer)

`fast` scans everything; `slow` marks the next valid write position.

```
slow = 0

for fast in 0..n:
    if arr[fast] is valid / should be kept:
        arr[slow] = arr[fast]
        slow++

// arr[0..slow] is the result
return slow
```

**Use for:** Remove Duplicates, Remove Element, Move Zeroes, Squares of Sorted Array

---

### Three Sum Pattern

```
sort(arr)

for i in 0..n-2:
    if i > 0 and arr[i] == arr[i-1]: continue  // skip duplicate pivot

    left = i + 1
    right = n - 1

    while left < right:
        s = arr[i] + arr[left] + arr[right]
        if s == 0:
            record (arr[i], arr[left], arr[right])
            while left < right and arr[left] == arr[left+1]: left++
            while left < right and arr[right] == arr[right-1]: right--
            left++
            right--
        elif s < 0: left++
        else: right--
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Two Sum (sorted array) | O(n) | O(1) |
| Three Sum | O(n²) | O(1) |
| Four Sum | O(n³) | O(1) |
| Container With Most Water | O(n) | O(1) |
| Remove Duplicates in-place | O(n) | O(1) |
| Squares of Sorted Array | O(n) | O(n) |

---

### Classic Problems

1. Two Sum II — LeetCode 167
2. 3Sum — LeetCode 15
3. 4Sum — LeetCode 18
4. Container With Most Water — LeetCode 11
5. Trapping Rain Water — LeetCode 42
6. Remove Duplicates from Sorted Array — LeetCode 26
7. Remove Duplicates II (allow up to 2) — LeetCode 80
8. Move Zeroes — LeetCode 283
9. Valid Palindrome — LeetCode 125
10. Squares of a Sorted Array — LeetCode 977
11. Sort Colors (Dutch Flag) — LeetCode 75

### Common Mistakes

- Forgetting to skip duplicates in 3Sum — produces duplicate triplets
- Using `left <= right` instead of `left < right` for converging pointers
- Not sorting the array first

---


### Dry Run: Two Sum II (Converging Pointers)

**Input:** `numbers = [2, 7, 11, 15]`, `target = 9`

| Step | left | right | sum | Action |
|------|------|-------|-----|--------|
| 1 | 0 | 3 | 2+15=17 | 17 > 9, right-- |
| 2 | 0 | 2 | 2+11=13 | 13 > 9, right-- |
| 3 | 0 | 1 | 2+7=9 | Match! Return [1, 2] |

**Result:** [1, 2]


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Container With Most Water | `container_with_most_water.rs` |
| Four Sum | `four_sum.rs` |
| Move Zeroes | `move_zeroes.rs` |
| Remove Duplicates Sorted | `remove_duplicates_sorted.rs` |
| Sort Colors | `sort_colors.rs` |
| Squares Of Sorted Array | `squares_of_sorted_array.rs` |
| Three Sum | `three_sum.rs` |
| Trapping Rain Water | `trapping_rain_water.rs` |
| Two Sum Ii | `two_sum_ii.rs` |
| Valid Palindrome | `valid_palindrome.rs` |
