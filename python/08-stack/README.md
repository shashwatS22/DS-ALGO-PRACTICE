# Stack

---

### Concept
Last-In-First-Out. The stack "remembers" state that may need to be revisited or undone. Classic use: matching openers with closers in nested structures, evaluating expressions, and implementing DFS iteratively.

### When to Use
- Balanced parentheses / bracket matching
- Expression evaluation (calculators, RPN)
- Undo/redo operations
- DFS traversal without recursion
- Histogram problems
- Decoding encoded strings

**Trigger keywords:** "valid parentheses", "evaluate expression", "decode string", "backspace string compare"

---

### Template A — Balanced Parentheses

```
stack = []
match = {')': '(', ']': '[', '}': '{'}

for c in s:
    if c in '([{':
        stack.append(c)
    elif c in ')]}':
        if not stack or stack[-1] != match[c]:
            return false
        stack.pop()

return len(stack) == 0
```

---

### Template B — Basic Calculator (+ and -)

```
stack = []
result = 0
sign = 1    // +1 or -1
i = 0

while i < len(s):
    c = s[i]
    if c.isdigit():
        num = 0
        while i < len(s) and s[i].isdigit():
            num = num * 10 + int(s[i])
            i++
        result += sign * num
        continue
    elif c == '+':
        sign = 1
    elif c == '-':
        sign = -1
    elif c == '(':
        stack.append(result)
        stack.append(sign)
        result = 0
        sign = 1
    elif c == ')':
        result = result * stack.pop() + stack.pop()
    i++

return result
```

---

### Template C — Decode String

```
stack = []
current_string = ""
current_num = 0

for c in s:
    if c.isdigit():
        current_num = current_num * 10 + int(c)
    elif c == '[':
        stack.append((current_string, current_num))
        current_string = ""
        current_num = 0
    elif c == ']':
        prev_string, num = stack.pop()
        current_string = prev_string + num * current_string
    else:
        current_string += c

return current_string
```

---

### Complexity

| Problem | Time | Space |
|---|---|---|
| Balanced parentheses | O(n) | O(n) |
| Basic Calculator | O(n) | O(n) |
| Decode String | O(n) | O(n) |
| Iterative DFS | O(V+E) | O(V) |

---

### Classic Problems

1. Valid Parentheses — LC 20
2. Min Stack — LC 155
3. Evaluate Reverse Polish Notation — LC 150
4. Basic Calculator — LC 224
5. Basic Calculator II — LC 227
6. Decode String — LC 394
7. Asteroid Collision — LC 735
8. Backspace String Compare — LC 844
9. Remove All Adjacent Duplicates in String — LC 1047
10. Maximum Nesting Depth of Parentheses — LC 1614

### Common Mistakes

- Not checking `stack` is non-empty before `stack[-1]`
- Off-by-one: forgetting to handle remaining elements in stack after loop

---


### Dry Run: Valid Parentheses

**Input:** `s = "()[]{}"`

| i | c | stack | Action |
|---|---|-------|--------|
| 0 | ( | [(] | push |
| 1 | ) | [] | match, pop |
| 2 | [ | [[] | push |
| 3 | ] | [] | match, pop |
| 4 | { | [{] | push |
| 5 | } | [] | match, pop |

**Result:** true (stack empty)


---

## Problems in This Folder

| Problem | File |
|---------|------|
| Asteroid Collision | `asteroid_collision.py` |
| Basic Calculator | `basic_calculator.py` |
| Basic Calculator Ii | `basic_calculator_ii.py` |
| Decode String | `decode_string.py` |
| Eval Rpn | `eval_rpn.py` |
| Min Stack | `min_stack.py` |
| Valid Parentheses | `valid_parentheses.py` |
