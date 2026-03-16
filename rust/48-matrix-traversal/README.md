# Matrix Traversal

---

### Concept
Grid problems are implicit graph problems where each cell is a node connected to its neighbors. Master direction arrays and boundary checks.

---

### Direction Arrays

```
// 4-directional
directions = [(0,1), (0,-1), (1,0), (-1,0)]

// 8-directional (includes diagonals)
directions = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]

// Check bounds
def in_bounds(r, c): return 0 <= r < rows and 0 <= c < cols
```

---

### Template — Spiral Order Traversal

```
result = []
top, bottom, left, right = 0, rows-1, 0, cols-1

while top <= bottom and left <= right:
    for c in range(left, right+1):  result.append(matrix[top][c])
    top++
    for r in range(top, bottom+1):  result.append(matrix[r][right])
    right--
    if top <= bottom:
        for c in range(right, left-1, -1): result.append(matrix[bottom][c])
        bottom--
    if left <= right:
        for r in range(bottom, top-1, -1): result.append(matrix[r][left])
        left++

return result
```

---

### Template — Rotate Matrix 90° Clockwise

```
// Step 1: Transpose
for i in range(n):
    for j in range(i+1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

// Step 2: Reverse each row
for row in matrix:
    row.reverse()
```

---

### Classic Problems

1. Spiral Matrix — LC 54
2. Rotate Image — LC 48
3. Set Matrix Zeroes — LC 73
4. Search a 2D Matrix — LC 74
5. Number of Islands — LC 200
6. Flood Fill — LC 733
7. Game of Life — LC 289
8. Maximal Square — LC 221
9. Diagonal Traverse — LC 498

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Flood Fill | `flood_fill.rs` |
| Game Of Life | `game_of_life.rs` |
| Number Of Islands | `number_of_islands.rs` |
| Rotate Image | `rotate_image.rs` |
| Search 2D Matrix Ii | `search_2d_matrix_ii.rs` |
| Set Matrix Zeroes | `set_matrix_zeroes.rs` |
| Spiral Matrix | `spiral_matrix.rs` |
