# Fast Slow Pointers

---

### Concept
Two pointers traverse the same structure at different speeds — slow moves 1 step, fast moves 2 steps. In a **cyclic** structure they must eventually meet. In a **non-cyclic** structure the fast pointer reaches the end. The mathematical proof: if a cycle exists, the relative speed difference of 1 means they close by 1 position per step inside the cycle, guaranteeing a meeting.

### When to Use
- Detect a cycle in a linked list
- Find the entry point (start) of a cycle
- Find the middle of a linked list
- Determine if a number is a happy number (implicit cycle)
- Find the duplicate in an array where values act as pointers

---

### Template A — Cycle Detection

```
slow = head
fast = head

while fast != null and fast.next != null:
    slow = slow.next
    fast = fast.next.next

    if slow == fast:
        return true   // cycle exists

return false   // fast reached end, no cycle
```

---

### Template B — Find Cycle Start (Entry Point)

Mathematical fact: if meeting point is at distance `k` from cycle start, and cycle start is at distance `d` from head, then `d == k (mod cycle_length)`. So resetting one pointer to head and advancing both by 1 makes them meet at the cycle start.

```
// Phase 1: detect
slow = head
fast = head
while fast != null and fast.next != null:
    slow = slow.next
    fast = fast.next.next
    if slow == fast: break

if fast == null or fast.next == null:
    return null   // no cycle

// Phase 2: find start
slow = head
while slow != fast:
    slow = slow.next
    fast = fast.next

return slow   // cycle start
```

---

### Template C — Middle of Linked List

```
slow = head
fast = head

while fast != null and fast.next != null:
    slow = slow.next
    fast = fast.next.next

return slow
// If even length: slow is the second middle node
// For first middle: stop when fast.next == null or fast.next.next == null
```

---

### Template D — Happy Number (Implicit Cycle)

```
slow = n
fast = next(n)   // one step

while fast != 1 and slow != fast:
    slow = next(slow)
    fast = next(next(fast))

return fast == 1

fn next(n):
    total = 0
    while n > 0:
        d = n % 10
        total += d * d
        n /= 10
    return total
```

---

### Template E — Find Duplicate Number (Array as Implicit Linked List)

Values are in range [1, n] so treat `arr[i]` as a pointer to index `arr[i]`.

```
slow = arr[0]
fast = arr[0]

// Phase 1
do:
    slow = arr[slow]
    fast = arr[arr[fast]]
while slow != fast

// Phase 2
slow = arr[0]
while slow != fast:
    slow = arr[slow]
    fast = arr[fast]

return slow
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Cycle detection | O(n) | O(1) |
| Find cycle start | O(n) | O(1) |
| Middle of linked list | O(n) | O(1) |
| Happy number | O(log n) | O(1) |
| Find duplicate (array) | O(n) | O(1) |

---

### Classic Problems

1. Linked List Cycle — LC 141
2. Linked List Cycle II (find start) — LC 142
3. Find the Duplicate Number — LC 287
4. Middle of the Linked List — LC 876
5. Happy Number — LC 202
6. Palindrome Linked List — LC 234 (find middle, reverse second half)
7. Circular Array Loop — LC 457

### Common Mistakes

- Not checking `fast != null AND fast.next != null` (causes null dereference)
- In "find cycle start", forgetting to reset `slow = head` after detection phase
- For middle of even-length list, deciding which of the two middle nodes to return

---


### Dry Run: Linked List Cycle Detection

**List:** 1 → 2 → 3 → 4 → 2 (cycle back to node 2)

| Step | slow | fast | Notes |
|------|------|------|-------|
| 0 | 1 | 1 | Start |
| 1 | 2 | 3 | 3 ≠ 2 |
| 2 | 3 | 2 | 2 ≠ 3 |
| 3 | 4 | 4 | Meet! Cycle exists |


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Find Duplicate Number | `find_duplicate_number.rs` |
| Happy Number | `happy_number.rs` |
| Linked List Cycle | `linked_list_cycle.rs` |
| Linked List Cycle Ii | `linked_list_cycle_ii.rs` |
| Middle Of Linked List | `middle_of_linked_list.rs` |
| Palindrome Linked List | `palindrome_linked_list.rs` |
