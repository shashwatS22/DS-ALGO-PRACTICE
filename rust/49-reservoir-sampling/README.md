# Reservoir Sampling

---

### Concept
Select K items uniformly at random from a stream of unknown size using O(K) space. For K=1: keep the first element; replace with probability 1/i for each subsequent i-th element.

### When to Use
- Random sampling from a stream
- Pick random node from linked list
- Randomly sample without knowing total size

---

### Template — Sample K Elements

```
import random

reservoir = []
for i, item in enumerate(stream):
    if i < k:
        reservoir.append(item)
    else:
        j = random.randint(0, i)
        if j < k:
            reservoir[j] = item

return reservoir
```

---

### Classic Problems

1. Linked List Random Node — LC 382
2. Random Pick Index — LC 398

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Linked List Random Node | `linked_list_random_node.rs` |
| Random Pick Index | `random_pick_index.rs` |
| Random Pick With Weight | `random_pick_with_weight.rs` |
