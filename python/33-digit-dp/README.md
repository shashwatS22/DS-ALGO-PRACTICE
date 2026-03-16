# Digit Dp

---

### Concept
Count numbers in range [1, N] satisfying a property, by processing digits left to right. Track: current digit position, whether the number is still bounded by N's digits (tight constraint), and accumulated state (sum of digits, count of certain digits, etc.).

### When to Use
- Count numbers ≤ N with digit sum divisible by K
- Count numbers without digit X
- Count stepping numbers in range

---

### Template

```
s = str(N)
n = len(s)

// dp(pos, tight, state)
// pos: current digit position
// tight: are we still bounded by N's digits?
// state: problem-specific (digit sum, previous digit, etc.)

from functools import lru_cache

@lru_cache(None)
def dp(pos, tight, state):
    if pos == n:
        return 1 if is_valid(state) else 0

    limit = int(s[pos]) if tight else 9
    result = 0

    for digit in range(0, limit + 1):
        new_tight = tight and (digit == limit)
        new_state = transition(state, digit)
        result += dp(pos + 1, new_tight, new_state)

    return result

return dp(0, True, initial_state)
```

---

### Classic Problems

1. Count Numbers with Unique Digits — LC 357
2. Digit Count in Range — LC 788
3. Numbers At Most N Given Digit Set — LC 902
4. Non-negative Integers without Consecutive Ones — LC 600
5. Count of Integers — LC 2719

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Count Numbers Unique Digits | `count_numbers_unique_digits.py` |
| Count Of Integers | `count_of_integers.py` |
| Non Negative Integers | `non_negative_integers.py` |
| Numbers At Most N | `numbers_at_most_n.py` |
