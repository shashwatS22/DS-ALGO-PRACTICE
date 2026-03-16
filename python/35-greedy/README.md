# Greedy

---

### Concept
Make the locally optimal choice at each step. A greedy algorithm works when the problem has the **greedy-choice property**: a local optimum leads to a global optimum. Always prove (or strongly intuit) correctness before coding.

### When to Use
- Interval scheduling / activity selection
- Minimizing or maximizing coverage
- When a sorted order reveals the optimal strategy

**Verify greedy with:** Can any deviation from the greedy choice ever lead to a better global result? If yes, greedy fails — use DP.

---

### Template A — Interval Scheduling (Max Non-Overlapping Intervals)

Sort by **end time**. Greedily pick interval with earliest end that doesn't conflict.

```
sort intervals by end time

last_end = -INF
count = 0

for start, end in intervals:
    if start >= last_end:
        count++
        last_end = end

return count
```

---

### Template B — Merge Overlapping Intervals

Sort by **start time**. Merge if current start ≤ last end.

```
sort intervals by start

merged = [intervals[0]]

for start, end in intervals[1:]:
    if start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)
    else:
        merged.append([start, end])

return merged
```

---

### Template C — Jump Game

```
max_reach = 0

for i in range(n):
    if i > max_reach: return false   // can't reach here
    max_reach = max(max_reach, i + jumps[i])

return true
```

---

### Template D — Jump Game II (Min Jumps)

```
jumps = 0
current_end = 0
farthest = 0

for i in range(n - 1):   // don't need to jump from last position
    farthest = max(farthest, i + nums[i])
    if i == current_end:
        jumps++
        current_end = farthest

return jumps
```

---

### Template E — Task Scheduler

```
counts = Counter(tasks)
max_count = max(counts.values())
max_count_tasks = sum(1 for c in counts.values() if c == max_count)

// Minimum time = max(n + 1 slots for most frequent task, just do all tasks)
return max(len(tasks), (max_count - 1) * (n + 1) + max_count_tasks)
```

---

### Classic Problems

1. Jump Game — LC 55
2. Jump Game II — LC 45
3. Merge Intervals — LC 56
4. Non-overlapping Intervals — LC 435
5. Meeting Rooms — LC 252
6. Meeting Rooms II — LC 253
7. Gas Station — LC 134
8. Candy — LC 135
9. Partition Labels — LC 763
10. Task Scheduler — LC 621
11. Minimum Number of Arrows to Burst Balloons — LC 452
12. Remove K Digits — LC 402
13. Largest Number — LC 179
14. Boats to Save People — LC 881

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Candy | `candy.py` |
| Gas Station | `gas_station.py` |
| Jump Game | `jump_game.py` |
| Jump Game Ii | `jump_game_ii.py` |
| Merge Intervals | `merge_intervals.py` |
| Min Arrows Burst Balloons | `min_arrows_burst_balloons.py` |
| Non Overlapping Intervals | `non_overlapping_intervals.py` |
| Partition Labels | `partition_labels.py` |
| Task Scheduler | `task_scheduler.py` |
