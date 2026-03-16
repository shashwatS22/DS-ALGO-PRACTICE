# Kmp

---

### Concept
Knuth-Morris-Pratt finds all occurrences of a pattern in a text in **O(n + m)** where n = text length, m = pattern length. Builds a **failure function** (prefix function) that tells you how many characters of the pattern you can skip on a mismatch.

### When to Use
- Find pattern in text, O(n + m) required
- Count occurrences of pattern in text
- Check if string is a rotation of another
- Shortest period of a string

---

### Template

```
fn kmp_search(text, pattern):
    // Build failure function
    m = len(pattern)
    lps = [0] * m   // longest proper prefix which is also suffix
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j++
        lps[i] = j

    // Search
    n = len(text)
    j = 0
    matches = []
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]
        if text[i] == pattern[j]:
            j++
        if j == m:
            matches.append(i - m + 1)   // match at index i - m + 1
            j = lps[j - 1]

    return matches
```

---

### Classic Problems

1. Find the Index of the First Occurrence in a String — LC 28
2. Repeated Substring Pattern — LC 459
3. Shortest Palindrome — LC 214
4. String Matching in an Array — LC 1408

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Repeated Substring Pattern | `repeated_substring_pattern.py` |
| Shortest Palindrome | `shortest_palindrome.py` |
| Str Str | `str_str.py` |
