# Trie

---

### Concept
A tree where each node represents one character. Each path from root to a leaf spells out a stored word. Enables O(L) insert and search where L = word length. Far better than hashing for prefix queries.

### When to Use
- Autocomplete / prefix matching
- Word dictionary with wildcard search
- Longest word in dictionary that is a prefix of another
- Replace words with shortest root

---

### Template — Trie Implementation

```
class TrieNode:
    def __init__(self):
        self.children = {}   // char -> TrieNode
        self.is_end = false

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = true

    def search(self, word):
        node = self.root
        for c in word:
            if c not in node.children: return false
            node = node.children[c]
        return node.is_end

    def starts_with(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children: return false
            node = node.children[c]
        return true
```

---

### Template — Wildcard Search (`.` matches any character)

```
def search_with_wildcard(word):
    fn dfs(node, i):
        if i == len(word): return node.is_end
        c = word[i]
        if c == '.':
            return any(dfs(child, i+1) for child in node.children.values())
        if c not in node.children: return false
        return dfs(node.children[c], i+1)
    return dfs(root, 0)
```

---

### Template — Word Search II (find all words in grid)

```
// Build trie from word list
// DFS over grid, traversing trie simultaneously
// When trie node is_end: record found word, mark to avoid duplicates

fn dfs(board, node, r, c, path):
    if node.is_end:
        result.add(path)
        node.is_end = false   // avoid duplicates

    temp = board[r][c]
    board[r][c] = '#'   // mark visited

    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if valid(nr, nc) and board[nr][nc] in node.children:
            dfs(board, node.children[board[nr][nc]], nr, nc, path + board[nr][nc])

    board[r][c] = temp   // restore
```

---

### Complexity

| Operation | Time | Space |
|---|---|---|
| Insert word of length L | O(L) | O(L × alphabet) |
| Search word | O(L) | O(1) |
| Prefix search | O(L) | O(1) |
| Build trie for n words avg length L | O(n × L) | O(n × L × alphabet) |

---

### Classic Problems

1. Implement Trie (Prefix Tree) — LC 208
2. Add and Search Word — LC 211
3. Word Search II — LC 212
4. Replace Words — LC 648
5. Design Search Autocomplete System — LC 642
6. Longest Word in Dictionary — LC 720
7. Index Pairs of a String — LC 1065
8. Maximum XOR of Two Numbers (XOR trie) — LC 421

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Add Search Word | `add_search_word.rs` |
| Implement Trie | `implement_trie.rs` |
| Maximum Xor | `maximum_xor.rs` |
| Replace Words | `replace_words.rs` |
| Word Search Ii | `word_search_ii.rs` |
