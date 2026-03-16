# Linked List

---

### Concept
Linked list problems require careful pointer reassignment without losing references. Use a **dummy/sentinel head** to avoid special-casing the first node. Draw out the pointer changes before coding.

### Key Techniques

---

### Template A — In-Place Reversal

```
prev = null
curr = head

while curr:
    next_node = curr.next   // save before overwriting
    curr.next = prev        // reverse pointer
    prev = curr             // advance prev
    curr = next_node        // advance curr

return prev   // new head
```

---

### Template B — Reverse Sublist [left, right]

```
dummy = ListNode(0)
dummy.next = head
prev = dummy

// Move prev to node before position `left`
for _ in range(left - 1):
    prev = prev.next

curr = prev.next

// Reverse `right - left` times
for _ in range(right - left):
    next_node = curr.next
    curr.next = next_node.next
    next_node.next = prev.next
    prev.next = next_node

return dummy.next
```

---

### Template C — Find Kth from End

```
fast = head
slow = head

// Advance fast by k steps
for _ in range(k):
    fast = fast.next

// Move both until fast reaches end
while fast:
    fast = fast.next
    slow = slow.next

return slow   // slow is now at kth from end
```

---

### Template D — Merge Two Sorted Lists

```
dummy = ListNode(0)
curr = dummy

while l1 and l2:
    if l1.val <= l2.val:
        curr.next = l1
        l1 = l1.next
    else:
        curr.next = l2
        l2 = l2.next
    curr = curr.next

curr.next = l1 or l2   // attach remaining

return dummy.next
```

---

### Template E — Reorder List (interleave first and second half)

```
// 1. Find middle (fast/slow pointers)
// 2. Reverse second half
// 3. Merge two halves alternately

slow, fast = head, head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

second = slow.next
slow.next = null

// Reverse second half
prev = null
curr = second
while curr:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
second = prev

// Merge
first = head
while second:
    tmp1, tmp2 = first.next, second.next
    first.next = second
    second.next = tmp1
    first = tmp1
    second = tmp2
```

---

### Classic Problems

1. Reverse Linked List — LC 206
2. Reverse Linked List II — LC 92
3. Merge Two Sorted Lists — LC 21
4. Remove Nth Node From End — LC 19
5. Reorder List — LC 143
6. Add Two Numbers — LC 2
7. Add Two Numbers II — LC 445
8. Copy List with Random Pointer — LC 138
9. LRU Cache — LC 146
10. Sort List — LC 148
11. Rotate List — LC 61
12. Partition List — LC 86

### Common Mistakes

- Losing a pointer before saving it
- Forgetting to null-terminate the first half when splitting
- Dummy head solves most "what if head changes" problems

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Add Two Numbers | `add_two_numbers.rs` |
| Copy List Random Pointer | `copy_list_random_pointer.rs` |
| Lru Cache | `lru_cache.rs` |
| Merge Two Sorted Lists | `merge_two_sorted_lists.rs` |
| Remove Nth From End | `remove_nth_from_end.rs` |
| Reorder List | `reorder_list.rs` |
| Reverse Linked List | `reverse_linked_list.rs` |
