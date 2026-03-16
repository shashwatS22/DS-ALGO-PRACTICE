# Test Case Plan (Pilot: 01–03)

Reference document for test cases per problem. Quick run uses first 2 samples; full run uses all samples + edge cases.

---

## 1. Two Pointers

### Move Zeroes

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [0, 1, 0, 3, 12]` | `[1, 3, 12, 0, 0]` |
| 2 | Edge | `nums = []` | `[]` |
| 3 | Edge | `nums = [1]` | `[1]` |
| 4 | Edge | `nums = [0, 1]` | `[1, 0]` |
| 5 | Edge | `nums = [0, 0, 0]` | `[0, 0, 0]` |
| 6 | Edge | `nums = [1, 2, 3]` | `[1, 2, 3]` |
| - | Benchmark | `n=1000,2000,4000,8000` | Time ratio ~2 for O(n) |

### Two Sum II

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `numbers = [2, 7, 11, 15], target = 9` | `[1, 2]` |
| 2 | Edge | `numbers = [1, 2], target = 3` | `[1, 2]` |
| 3 | Edge | `numbers = [1, 2, 3, 4], target = 7` | `[3, 4]` |
| - | Benchmark | `n=1000,...` | Time ratio ~2 for O(n) |

### Valid Palindrome

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `s = "A man, a plan, a canal: Panama"` | `true` |
| 2 | Sample | `s = "race a car"` | `false` |
| 3 | Edge | `s = ""` | `true` |
| 4 | Edge | `s = "a"` | `true` |
| 5 | Edge | `s = "ab"` | `false` |

### Remove Duplicates from Sorted Array

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [1, 1, 2, 3, 3, 4]` | `k = 4, nums[:4] = [1, 2, 3, 4]` |
| 2 | Edge | `nums = [1]` | `k = 1, nums[:1] = [1]` |
| 3 | Edge | `nums = [1, 2, 3]` | `k = 3, nums[:3] = [1, 2, 3]` |

### Squares of a Sorted Array

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [-4, -1, 0, 3, 10]` | `[0, 1, 9, 16, 100]` |
| 2 | Edge | `nums = [0]` | `[0]` |
| 3 | Edge | `nums = [-1, 0, 1]` | `[0, 1, 1]` |

### Container With Most Water

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `height = [1, 8, 6, 2, 5, 4, 8, 3, 7]` | `49` |
| 2 | Edge | `height = [1, 1]` | `1` |
| 3 | Edge | `height = [1, 2, 1]` | `2` |
| - | Benchmark | `n=1000,...` | Time ratio ~2 for O(n) |

### 3Sum

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [-1, 0, 1, 2, -1, -4]` | `[[-1, -1, 2], [-1, 0, 1]]` |
| 2 | Edge | `nums = []` | `[]` |
| 3 | Edge | `nums = [0, 0, 0]` | `[[0, 0, 0]]` |

### Sort Colors

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [2, 0, 2, 1, 1, 0]` | `[0, 0, 1, 1, 2, 2]` |
| 2 | Edge | `nums = [0]` | `[0]` |
| 3 | Edge | `nums = [1, 0]` | `[0, 1]` |
| 4 | Edge | `nums = [1, 1, 1]` | `[1, 1, 1]` |

### Trapping Rain Water

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` | `6` |
| 2 | Edge | `height = [1]` | `0` |
| 3 | Edge | `height = [1, 2, 1]` | `0` |

### 4Sum

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [1, 0, -1, 0, -2, 2], target = 0` | `[[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]` |
| 2 | Edge | `nums = [1, 0, -1, 0], target = 0` | `[[-1, 0, 0, 1]]` |

---

## 2. Sliding Window

### Maximum Average Subarray I

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [1, 12, -5, -6, 50, 3], k = 4` | `12.75` |
| 2 | Edge | `nums = [1], k = 1` | `1.0` |
| 3 | Edge | `nums = [1, 2, 3], k = 3` | `2.0` |
| - | Benchmark | `n=1000,...` | Time ratio ~2 for O(n) |

### Longest Substring Without Repeating Characters

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `s = "abcabcbb"` | `3` |
| 2 | Sample | `s = "bbbbb"` | `1` |
| 3 | Edge | `s = ""` | `0` |
| 4 | Edge | `s = "a"` | `1` |
| 5 | Edge | `s = "aa"` | `1` |
| - | Benchmark | `n=1000,...` | Time ratio ~2 for O(n) |

### Permutation in String

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `s1 = "ab", s2 = "eidbaooo"` | `true` |
| 2 | Edge | `s1 = "a", s2 = "a"` | `true` |
| 3 | Edge | `s1 = "ab", s2 = "a"` | `false` |

### Fruit Into Baskets

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `fruits = [1, 2, 1, 2, 3]` | `4` |
| 2 | Edge | `fruits = [1]` | `1` |
| 3 | Edge | `fruits = [1, 1, 1]` | `3` |

### Longest Repeating Character Replacement

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `s = "AABABBA", k = 1` | `4` |
| 2 | Edge | `s = "A", k = 0` | `1` |
| 3 | Edge | `s = "AB", k = 1` | `2` |

### Sliding Window Maximum

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3` | `[3, 3, 5, 5, 6, 7]` |
| 2 | Edge | `nums = [1, 2], k = 2` | `[2]` |
| 3 | Edge | `nums = [1, 2, 3], k = 3` | `[3]` |

---

## 3. Binary Search

### Binary Search

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [-1, 0, 3, 5, 9, 12], target = 9` | `4` |
| 2 | Edge | `nums = [5], target = 5` | `0` |
| 3 | Edge | `nums = [5], target = 3` | `-1` |
| 4 | Edge | `nums = [1, 2, 3], target = 1` | `0` |
| 5 | Edge | `nums = [1, 2, 3], target = 3` | `2` |
| 6 | Edge | `nums = [1, 2, 4], target = 3` | `-1` |
| - | Benchmark | `n=1000,...` | Time ratio ~1 for O(log n) |

### Find First and Last Position

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [5, 7, 7, 8, 8, 10], target = 8` | `[3, 4]` |
| 2 | Edge | `nums = [5], target = 5` | `[0, 0]` |
| 3 | Edge | `nums = [1, 2, 3], target = 4` | `[-1, -1]` |
| - | Benchmark | `n=1000,...` | Time ratio ~1 for O(log n) |

### Find Minimum in Rotated Sorted Array

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [3, 4, 5, 1, 2]` | `1` |
| 2 | Edge | `nums = [1]` | `1` |
| 3 | Edge | `nums = [2, 1]` | `1` |

### Search in Rotated Sorted Array

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [4, 5, 6, 7, 0, 1, 2], target = 0` | `4` |
| 2 | Edge | `nums = [1], target = 1` | `0` |
| 3 | Edge | `nums = [1], target = 0` | `-1` |

### Koko Eating Bananas

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `piles = [3, 6, 7, 11], h = 8` | `4` |
| 2 | Edge | `piles = [1], h = 1` | `1` |
| 3 | Edge | `piles = [3, 6, 7, 11], h = 4` | `11` |
| - | Benchmark | `n=1000,...` | Time ratio ~1 |

### Capacity To Ship Packages

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], days = 5` | `15` |
| 2 | Edge | `weights = [1], days = 1` | `1` |
| 3 | Edge | `weights = [1, 2, 3], days = 3` | `3` |
| - | Benchmark | `n=1000,...` | Time ratio ~1 |

### Split Array Largest Sum

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums = [7, 2, 5, 10, 8], m = 2` | `18` |
| 2 | Edge | `nums = [1], m = 1` | `1` |
| 3 | Edge | `nums = [1, 2], m = 2` | `2` |

### Median of Two Sorted Arrays

| # | Type | Input | Expected |
|---|------|-------|----------|
| 1 | Sample | `nums1 = [1, 3], nums2 = [2]` | `2.0` |
| 2 | Sample | `nums1 = [1, 2], nums2 = [3, 4]` | `2.5` |
| 3 | Edge | `nums1 = [1], nums2 = []` | `1.0` |
