# Bit Manipulation

---

### Concept
Work directly on the binary representation of integers. Operations are O(1) and often replace O(n) loops. Key operations and identities form the building blocks.

---

### Core Operations

| Operation | Code | Notes |
|---|---|---|
| Check bit i | `(n >> i) & 1` | Returns 0 or 1 |
| Set bit i | `n \| (1 << i)` | Forces bit to 1 |
| Clear bit i | `n & ~(1 << i)` | Forces bit to 0 |
| Toggle bit i | `n ^ (1 << i)` | Flips bit |
| Lowest set bit | `n & (-n)` | Isolates lowest 1 |
| Remove lowest set bit | `n & (n-1)` | Clears lowest 1 |
| Check power of 2 | `n > 0 and (n & (n-1)) == 0` | Exactly one 1 bit |
| Count set bits | `bin(n).count('1')` | Or Brian Kernighan |
| Swap without temp | `a ^= b; b ^= a; a ^= b` | XOR swap |

---

### XOR Properties

```
a ^ a = 0         // XOR with self = 0
a ^ 0 = a         // XOR with 0 = identity
a ^ b = b ^ a     // commutative
(a ^ b) ^ c = a ^ (b ^ c)   // associative
```

**Find single non-duplicate:** XOR all elements — paired elements cancel out.

```
result = 0
for x in arr: result ^= x
return result   // the unpaired element
```

---

### Template — Count Set Bits (Brian Kernighan)

```
count = 0
while n:
    n &= (n - 1)   // remove lowest set bit
    count++
return count
```

---

### Template — Enumerate All Subsets of a Bitmask

```
mask = full_mask
subset = mask

while subset > 0:
    process(subset)
    subset = (subset - 1) & mask   // next subset
```

---

### Template — Two Missing/Different Numbers (Single Number III)

```
// XOR all: result = a ^ b (the two different numbers)
xor = 0
for x in nums: xor ^= x

// Find any differing bit (lowest set bit)
diff_bit = xor & (-xor)

// Split into two groups by this bit
a = b = 0
for x in nums:
    if x & diff_bit: a ^= x
    else:            b ^= x

return [a, b]
```

---

### Classic Problems

1. Single Number — LC 136
2. Single Number II — LC 137
3. Single Number III — LC 260
4. Number of 1 Bits — LC 191
5. Reverse Bits — LC 190
6. Missing Number — LC 268
7. Sum of Two Integers (no + or -) — LC 371
8. Counting Bits — LC 338
9. Power of Two — LC 231
10. Find the Difference — LC 389
11. Maximum XOR of Two Numbers in Array — LC 421
12. Bitwise AND of Numbers Range — LC 201
13. Subsets (bitmask enumeration) — LC 78
14. XOR Queries of a Subarray — LC 1310

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Counting Bits | `counting_bits.py` |
| Maximum Xor | `maximum_xor.py` |
| Missing Number | `missing_number.py` |
| Number Of 1 Bits | `number_of_1_bits.py` |
| Single Number | `single_number.py` |
| Single Number Ii | `single_number_ii.py` |
| Single Number Iii | `single_number_iii.py` |
| Sum Of Two Integers | `sum_of_two_integers.py` |
