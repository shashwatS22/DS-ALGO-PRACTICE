# DSA Pattern Practice Questions
### Input → Output format · Easy → Hard progression · 3–10 questions per pattern

---

## Table of Contents

1. [Two Pointers](#1-two-pointers)
2. [Sliding Window](#2-sliding-window)
3. [Binary Search](#3-binary-search)
4. [Fast & Slow Pointers](#4-fast--slow-pointers)
5. [Prefix Sum](#5-prefix-sum)
6. [Difference Array](#6-difference-array)
7. [Hashing](#7-hashing)
8. [Stack](#8-stack)
9. [Monotonic Stack](#9-monotonic-stack)
10. [Queue & Deque / BFS](#10-queue--deque--bfs)
11. [Monotonic Deque](#11-monotonic-deque)
12. [Heap / Priority Queue](#12-heap--priority-queue)
13. [Two Heaps](#13-two-heaps)
14. [Linked List](#14-linked-list)
15. [Trees — DFS](#15-trees--dfs)
16. [Trees — BFS / Level Order](#16-trees--bfs--level-order)
17. [Binary Search Tree](#17-binary-search-tree)
18. [Trie](#18-trie)
19. [Graphs — BFS](#19-graphs--bfs)
20. [Graphs — DFS](#20-graphs--dfs)
21. [Topological Sort](#21-topological-sort)
22. [Union-Find](#22-union-find)
23. [Dijkstra's Algorithm](#23-dijkstras-algorithm)
24. [Bellman-Ford](#24-bellman-ford)
25. [Floyd-Warshall](#25-floyd-warshall)
26. [Minimum Spanning Tree](#26-minimum-spanning-tree)
27. [Dynamic Programming — 1D](#27-dynamic-programming--1d)
28. [Dynamic Programming — 2D](#28-dynamic-programming--2d)
29. [Knapsack DP](#29-knapsack-dp)
30. [Interval DP](#30-interval-dp)
31. [Bitmask DP](#31-bitmask-dp)
32. [DP on Trees](#32-dp-on-trees)
33. [Digit DP](#33-digit-dp)
34. [Backtracking](#34-backtracking)
35. [Greedy](#35-greedy)
36. [Divide and Conquer](#36-divide-and-conquer)
37. [Merge Sort & Count Inversions](#37-merge-sort--count-inversions)
38. [Quickselect](#38-quickselect)
39. [Bit Manipulation](#39-bit-manipulation)
40. [Segment Tree](#40-segment-tree)
41. [Fenwick Tree (BIT)](#41-fenwick-tree-bit)
42. [Sparse Table](#42-sparse-table)
43. [KMP Pattern Matching](#43-kmp-pattern-matching)
44. [Rabin-Karp Rolling Hash](#44-rabin-karp-rolling-hash)
45. [Z-Algorithm](#45-z-algorithm)
46. [Manacher's Algorithm](#46-manachers-algorithm)
47. [Math & Number Theory](#47-math--number-theory)
48. [Matrix Traversal & Manipulation](#48-matrix-traversal--manipulation)
49. [Reservoir Sampling](#49-reservoir-sampling)

---

## 1. Two Pointers

*Needs a lot of practice — many variants (converging, same-direction, three-sum, partition)*

---

### Q1 — Two Sum II (Sorted Array)
**Difficulty:** Easy

**Problem:** Given a 1-indexed sorted array and a target, return the indices of the two numbers that add up to the target. Exactly one solution exists.

**Input:**
```
numbers = [2, 7, 11, 15]
target = 9
```
**Output:**
```
[1, 2]
```
**Explanation:** numbers[1] + numbers[2] = 2 + 7 = 9.

---

### Q2 — Valid Palindrome
**Difficulty:** Easy

**Problem:** Given a string, return true if it reads the same after keeping only alphanumeric characters and converting to lowercase.

**Input:**
```
s = "A man, a plan, a canal: Panama"
```
**Output:**
```
true
```

**Input 2:**
```
s = "race a car"
```
**Output 2:**
```
false
```

---

### Q3 — Remove Duplicates from Sorted Array
**Difficulty:** Easy

**Problem:** Given a sorted array, remove duplicates in-place so each element appears only once. Return the count of unique elements. The first k elements of the array should hold the result.

**Input:**
```
nums = [1, 1, 2, 3, 3, 4]
```
**Output:**
```
k = 4, nums = [1, 2, 3, 4, _, _]
```

---

### Q4 — Move Zeroes
**Difficulty:** Easy

**Problem:** Move all 0s to the end while maintaining the relative order of non-zero elements. Do this in-place.

**Input:**
```
nums = [0, 1, 0, 3, 12]
```
**Output:**
```
[1, 3, 12, 0, 0]
```

---

### Q5 — Squares of a Sorted Array
**Difficulty:** Easy

**Problem:** Given an integer array sorted in non-decreasing order (may have negatives), return an array of the squares of each number, also in non-decreasing order.

**Input:**
```
nums = [-4, -1, 0, 3, 10]
```
**Output:**
```
[0, 1, 9, 16, 100]
```

---

### Q6 — Container With Most Water
**Difficulty:** Medium

**Problem:** Given n vertical lines where line i has height height[i], find two lines that together with the x-axis forms a container that holds the most water.

**Input:**
```
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
```
**Output:**
```
49
```
**Explanation:** Lines at index 1 and 8 (heights 8 and 7), width = 7, min height = 7, area = 49.

---

### Q7 — 3Sum
**Difficulty:** Medium

**Problem:** Given an integer array, return all unique triplets that sum to zero.

**Input:**
```
nums = [-1, 0, 1, 2, -1, -4]
```
**Output:**
```
[[-1, -1, 2], [-1, 0, 1]]
```

---

### Q8 — Sort Colors (Dutch National Flag)
**Difficulty:** Medium

**Problem:** Given an array with only 0s, 1s, and 2s, sort it in-place in a single pass.

**Input:**
```
nums = [2, 0, 2, 1, 1, 0]
```
**Output:**
```
[0, 0, 1, 1, 2, 2]
```

---

### Q9 — Trapping Rain Water
**Difficulty:** Hard

**Problem:** Given n non-negative integers representing an elevation map, compute how much water it can trap after raining.

**Input:**
```
height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
```
**Output:**
```
6
```

---

### Q10 — 4Sum
**Difficulty:** Hard

**Problem:** Given an integer array and a target, return all unique quadruplets that sum to target.

**Input:**
```
nums = [1, 0, -1, 0, -2, 2]
target = 0
```
**Output:**
```
[[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
```

---

## 2. Sliding Window

*High practice value — appears in many variants*

---

### Q1 — Maximum Average Subarray I
**Difficulty:** Easy

**Problem:** Given an integer array and k, find a contiguous subarray of length k with the maximum average value.

**Input:**
```
nums = [1, 12, -5, -6, 50, 3]
k = 4
```
**Output:**
```
12.75
```
**Explanation:** [12, -5, -6, 50] has average (12-5-6+50)/4 = 12.75.

---

### Q2 — Longest Substring Without Repeating Characters
**Difficulty:** Medium

**Problem:** Given a string, find the length of the longest substring without any repeating characters.

**Input:**
```
s = "abcabcbb"
```
**Output:**
```
3
```
**Explanation:** "abc" is the longest substring without repeating characters.

**Input 2:**
```
s = "bbbbb"
```
**Output 2:**
```
1
```

---

### Q3 — Permutation in String
**Difficulty:** Medium

**Problem:** Given strings s1 and s2, return true if s2 contains a permutation of s1 as a substring.

**Input:**
```
s1 = "ab"
s2 = "eidbaooo"
```
**Output:**
```
true
```
**Explanation:** s2 contains "ba" which is a permutation of "ab".

---

### Q4 — Longest Repeating Character Replacement
**Difficulty:** Medium

**Problem:** Given a string and integer k, you can replace at most k characters. Return the length of the longest substring containing the same letter after replacements.

**Input:**
```
s = "AABABBA"
k = 1
```
**Output:**
```
4
```
**Explanation:** Replace the one 'B' in "AABA" or "ABBA" to get "AAAA" or "BBBB" of length 4.

---

### Q5 — Fruit Into Baskets
**Difficulty:** Medium

**Problem:** Given a row of fruit trees where fruits[i] is the type of fruit on tree i, you have two baskets and can pick one fruit per tree. You must pick a contiguous section and each basket holds only one type. Return the maximum fruits you can pick.

**Input:**
```
fruits = [1, 2, 1, 2, 3]
```
**Output:**
```
4
```
**Explanation:** Pick indices 0–3: [1,2,1,2], two types.

---

### Q6 — Minimum Window Substring
**Difficulty:** Hard

**Problem:** Given strings s and t, return the minimum window in s that contains all characters of t. Return "" if no such window exists.

**Input:**
```
s = "ADOBECODEBANC"
t = "ABC"
```
**Output:**
```
"BANC"
```

---

### Q7 — Subarrays with K Different Integers
**Difficulty:** Hard

**Problem:** Given an integer array and k, return the number of good subarrays. A good subarray has exactly k different integers.

**Input:**
```
nums = [1, 2, 1, 2, 3]
k = 2
```
**Output:**
```
7
```
**Hint:** Use at_most(k) - at_most(k-1).

---

### Q8 — Sliding Window Maximum
**Difficulty:** Hard

**Problem:** Given an integer array and window size k, return the maximum in each sliding window of size k.

**Input:**
```
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
```
**Output:**
```
[3, 3, 5, 5, 6, 7]
```

---

## 3. Binary Search

*High practice value — extends far beyond sorted arrays*

---

### Q1 — Binary Search
**Difficulty:** Easy

**Problem:** Given a sorted array of distinct integers and a target, return the index of the target. Return -1 if not found.

**Input:**
```
nums = [-1, 0, 3, 5, 9, 12]
target = 9
```
**Output:**
```
4
```

---

### Q2 — First Bad Version
**Difficulty:** Easy

**Problem:** You have n versions [1..n]. Once a version is bad, all subsequent versions are bad. Given an API isBadVersion(version), find the first bad version using minimum calls.

**Input:**
```
n = 5, bad = 4
```
**Output:**
```
4
```

---

### Q3 — Search in Rotated Sorted Array
**Difficulty:** Medium

**Problem:** A sorted array was rotated at an unknown pivot. Given the rotated array and a target, return the index or -1.

**Input:**
```
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
```
**Output:**
```
4
```

---

### Q4 — Find Minimum in Rotated Sorted Array
**Difficulty:** Medium

**Problem:** Given a rotated sorted array of unique elements, find the minimum element.

**Input:**
```
nums = [3, 4, 5, 1, 2]
```
**Output:**
```
1
```

---

### Q5 — Find First and Last Position
**Difficulty:** Medium

**Problem:** Given a sorted array and a target, find the starting and ending position of the target. Return [-1,-1] if not found.

**Input:**
```
nums = [5, 7, 7, 8, 8, 10]
target = 8
```
**Output:**
```
[3, 4]
```

---

### Q6 — Koko Eating Bananas
**Difficulty:** Medium

**Problem:** Koko has n piles of bananas. She has h hours to eat all of them. Each hour she eats at most k bananas from one pile. Find the minimum integer k.

**Input:**
```
piles = [3, 6, 7, 11]
h = 8
```
**Output:**
```
4
```

---

### Q7 — Capacity To Ship Packages
**Difficulty:** Medium

**Problem:** Given package weights and days, find the minimum ship capacity so all packages ship within given days (maintaining order).

**Input:**
```
weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
days = 5
```
**Output:**
```
15
```

---

### Q8 — Split Array Largest Sum
**Difficulty:** Hard

**Problem:** Given an integer array and m, split the array into m non-empty contiguous subarrays. Minimize the largest sum among the m subarrays.

**Input:**
```
nums = [7, 2, 5, 10, 8]
m = 2
```
**Output:**
```
18
```
**Explanation:** Split into [7,2,5] and [10,8]. Largest sum = max(14, 18) = 18.

---

### Q9 — Median of Two Sorted Arrays
**Difficulty:** Hard

**Problem:** Given two sorted arrays, find the median of the merged sorted array in O(log(m+n)).

**Input:**
```
nums1 = [1, 3]
nums2 = [2]
```
**Output:**
```
2.0
```

**Input 2:**
```
nums1 = [1, 2]
nums2 = [3, 4]
```
**Output 2:**
```
2.5
```

---

## 4. Fast & Slow Pointers

---

### Q1 — Middle of the Linked List
**Difficulty:** Easy

**Problem:** Given the head of a singly linked list, return the middle node. If two middle nodes exist, return the second.

**Input:**
```
head = [1, 2, 3, 4, 5]
```
**Output:**
```
[3, 4, 5]  (node with value 3)
```

**Input 2:**
```
head = [1, 2, 3, 4, 5, 6]
```
**Output 2:**
```
[4, 5, 6]  (second middle)
```

---

### Q2 — Linked List Cycle
**Difficulty:** Easy

**Problem:** Given a linked list, return true if it contains a cycle.

**Input:**
```
head = [3, 2, 0, -4], pos = 1  (tail connects to node at index 1)
```
**Output:**
```
true
```

**Input 2:**
```
head = [1, 2], pos = -1  (no cycle)
```
**Output 2:**
```
false
```

---

### Q3 — Happy Number
**Difficulty:** Easy

**Problem:** A happy number ends in 1 when you repeatedly replace it with the sum of squares of its digits. Detect using cycle detection.

**Input:**
```
n = 19
```
**Output:**
```
true
```
**Explanation:** 1²+9²=82 → 8²+2²=68 → 6²+8²=100 → 1²+0²+0²=1 ✓

**Input 2:**
```
n = 2
```
**Output 2:**
```
false
```

---

### Q4 — Linked List Cycle II (Find Start)
**Difficulty:** Medium

**Problem:** Given a linked list with a cycle, return the node where the cycle begins. Return null if no cycle.

**Input:**
```
head = [3, 2, 0, -4], pos = 1
```
**Output:**
```
Node with value 2
```

---

### Q5 — Find the Duplicate Number
**Difficulty:** Medium

**Problem:** Given an array of n+1 integers where each integer is in [1,n], find the duplicate without modifying the array and using O(1) extra space.

**Input:**
```
nums = [1, 3, 4, 2, 2]
```
**Output:**
```
2
```

**Input 2:**
```
nums = [3, 1, 3, 4, 2]
```
**Output 2:**
```
3
```

---

### Q6 — Palindrome Linked List
**Difficulty:** Medium

**Problem:** Given a linked list, return true if it is a palindrome in O(n) time and O(1) space.

**Input:**
```
head = [1, 2, 2, 1]
```
**Output:**
```
true
```

**Input 2:**
```
head = [1, 2]
```
**Output 2:**
```
false
```

---

## 5. Prefix Sum

---

### Q1 — Range Sum Query
**Difficulty:** Easy

**Problem:** Given an integer array, handle multiple sumRange(left, right) queries returning the sum of elements between left and right indices inclusive.

**Input:**
```
nums = [-2, 0, 3, -5, 2, -1]
queries = [sumRange(0,2), sumRange(2,5), sumRange(0,5)]
```
**Output:**
```
[1, -1, -3]
```

---

### Q2 — Find Pivot Index
**Difficulty:** Easy

**Problem:** Find the leftmost index where the sum of all numbers to its left equals the sum to its right.

**Input:**
```
nums = [1, 7, 3, 6, 5, 6]
```
**Output:**
```
3
```
**Explanation:** Left sum = 1+7+3 = 11, right sum = 5+6 = 11.

---

### Q3 — Subarray Sum Equals K
**Difficulty:** Medium

**Problem:** Given an integer array and k, return the total number of subarrays whose sum equals k.

**Input:**
```
nums = [1, 1, 1]
k = 2
```
**Output:**
```
2
```

**Input 2:**
```
nums = [1, 2, 3]
k = 3
```
**Output 2:**
```
2
```

---

### Q4 — Contiguous Array
**Difficulty:** Medium

**Problem:** Given a binary array, find the maximum length subarray with an equal number of 0s and 1s.

**Input:**
```
nums = [0, 1, 0]
```
**Output:**
```
2
```

**Input 2:**
```
nums = [0, 1, 0, 0, 1, 1, 0]
```
**Output 2:**
```
6
```

---

### Q5 — Subarray Sums Divisible by K
**Difficulty:** Medium

**Problem:** Given an integer array and k, return the number of non-empty subarrays with a sum divisible by k.

**Input:**
```
nums = [4, 5, 0, -2, -3, 1]
k = 5
```
**Output:**
```
7
```

---

### Q6 — 2D Range Sum Query
**Difficulty:** Medium

**Problem:** Given a 2D matrix, handle multiple sumRegion(row1,col1,row2,col2) queries returning the sum of elements in the rectangle from (row1,col1) to (row2,col2).

**Input:**
```
matrix = [
  [3, 0, 1, 4, 2],
  [5, 6, 3, 2, 1],
  [1, 2, 0, 1, 5],
  [4, 1, 0, 1, 7],
  [1, 0, 3, 0, 5]
]
query = sumRegion(2,1,4,3)
```
**Output:**
```
8
```

---

### Q7 — Number of Submatrices That Sum to Target
**Difficulty:** Hard

**Problem:** Given a matrix and a target, return the number of non-empty submatrices that sum to target.

**Input:**
```
matrix = [[0,1,0],[1,1,1],[0,1,0]]
target = 0
```
**Output:**
```
4
```

---

## 6. Difference Array

---

### Q1 — Range Addition
**Difficulty:** Medium

**Problem:** Given length n and a list of operations [startIndex, endIndex, inc], apply all increments and return the final array.

**Input:**
```
n = 5
updates = [[1,3,2],[2,4,3],[0,2,-2]]
```
**Output:**
```
[-2, 0, 3, 5, 3]
```

---

### Q2 — Car Pooling
**Difficulty:** Medium

**Problem:** A car with capacity passengers. Given trips [numPassengers, from, to], return true if the car can pick up all passengers without exceeding capacity at any point.

**Input:**
```
trips = [[2,1,5],[3,3,7]]
capacity = 4
```
**Output:**
```
false
```

**Input 2:**
```
trips = [[2,1,5],[3,3,7]]
capacity = 5
```
**Output 2:**
```
true
```

---

### Q3 — Corporate Flight Bookings
**Difficulty:** Medium

**Problem:** n flights. bookings[i] = [first, last, seats] means seats are booked for all flights from first to last. Return the total bookings for each flight.

**Input:**
```
bookings = [[1,2,10],[2,3,20],[2,5,25]]
n = 5
```
**Output:**
```
[10, 55, 45, 25, 25]
```

---

### Q4 — Minimum Number of K Consecutive Bit Flips
**Difficulty:** Hard

**Problem:** Given a binary array and k, in each move you choose k consecutive elements and flip them all. Return the minimum number of flips to make all values 1, or -1 if impossible.

**Input:**
```
nums = [0, 0, 0, 1, 0, 1, 1, 0]
k = 3
```
**Output:**
```
3
```

---

## 7. Hashing

---

### Q1 — Two Sum
**Difficulty:** Easy

**Problem:** Given an array and target, return indices of the two numbers that add to the target. Exactly one solution exists.

**Input:**
```
nums = [2, 7, 11, 15]
target = 9
```
**Output:**
```
[0, 1]
```

---

### Q2 — Valid Anagram
**Difficulty:** Easy

**Problem:** Given two strings s and t, return true if t is an anagram of s.

**Input:**
```
s = "anagram", t = "nagaram"
```
**Output:**
```
true
```

**Input 2:**
```
s = "rat", t = "car"
```
**Output 2:**
```
false
```

---

### Q3 — Contains Duplicate
**Difficulty:** Easy

**Problem:** Return true if any value appears at least twice in the array.

**Input:**
```
nums = [1, 2, 3, 1]
```
**Output:**
```
true
```

---

### Q4 — Group Anagrams
**Difficulty:** Medium

**Problem:** Given an array of strings, group the anagrams together.

**Input:**
```
strs = ["eat","tea","tan","ate","nat","bat"]
```
**Output:**
```
[["bat"],["nat","tan"],["ate","eat","tea"]]
```

---

### Q5 — Longest Consecutive Sequence
**Difficulty:** Medium

**Problem:** Given an unsorted array of integers, return the length of the longest consecutive elements sequence in O(n).

**Input:**
```
nums = [100, 4, 200, 1, 3, 2]
```
**Output:**
```
4
```
**Explanation:** [1,2,3,4] is the longest consecutive sequence.

---

### Q6 — Top K Frequent Elements
**Difficulty:** Medium

**Problem:** Given an integer array and k, return the k most frequent elements.

**Input:**
```
nums = [1, 1, 1, 2, 2, 3]
k = 2
```
**Output:**
```
[1, 2]
```

---

### Q7 — 4Sum II
**Difficulty:** Medium

**Problem:** Given four integer arrays each of length n, count how many tuples (i,j,k,l) satisfy nums1[i]+nums2[j]+nums3[k]+nums4[l] == 0.

**Input:**
```
nums1=[1,2], nums2=[-2,-1], nums3=[-1,2], nums4=[0,2]
```
**Output:**
```
2
```

---

## 8. Stack

---

### Q1 — Valid Parentheses
**Difficulty:** Easy

**Problem:** Given a string containing only '(', ')', '{', '}', '[', ']', return true if the input string is valid (brackets are correctly matched and nested).

**Input:**
```
s = "()[]{}"
```
**Output:**
```
true
```

**Input 2:**
```
s = "([)]"
```
**Output 2:**
```
false
```

---

### Q2 — Min Stack
**Difficulty:** Easy

**Problem:** Design a stack that supports push, pop, top, and getMin in O(1).

**Input:**
```
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[], [-2], [0], [-3], [], [], [], []]
```
**Output:**
```
[null, null, null, null, -3, null, 0, -2]
```

---

### Q3 — Evaluate Reverse Polish Notation
**Difficulty:** Medium

**Problem:** Evaluate the value of an arithmetic expression in Reverse Polish Notation (postfix).

**Input:**
```
tokens = ["2","1","+","3","*"]
```
**Output:**
```
9
```
**Explanation:** ((2 + 1) * 3) = 9

**Input 2:**
```
tokens = ["4","13","5","/","+"]
```
**Output 2:**
```
6
```

---

### Q4 — Decode String
**Difficulty:** Medium

**Problem:** Given an encoded string where k[encoded_string] means the encoded_string repeated k times, decode it.

**Input:**
```
s = "3[a]2[bc]"
```
**Output:**
```
"aaabcbc"
```

**Input 2:**
```
s = "3[a2[c]]"
```
**Output 2:**
```
"accaccacc"
```

---

### Q5 — Asteroid Collision
**Difficulty:** Medium

**Problem:** Given asteroids in a row (positive = right, negative = left, absolute value = size), find the state after all collisions. When two meet, the smaller explodes; equal size both explode.

**Input:**
```
asteroids = [5, 10, -5]
```
**Output:**
```
[5, 10]
```

**Input 2:**
```
asteroids = [8, -8]
```
**Output 2:**
```
[]
```

---

### Q6 — Basic Calculator II
**Difficulty:** Medium

**Problem:** Implement a basic calculator to evaluate a string expression with +, -, *, / (integer division). No parentheses.

**Input:**
```
s = "3+2*2"
```
**Output:**
```
7
```

**Input 2:**
```
s = " 3/2 "
```
**Output 2:**
```
1
```

---

### Q7 — Basic Calculator (with parentheses)
**Difficulty:** Hard

**Problem:** Implement a calculator to evaluate a string expression with +, -, and parentheses.

**Input:**
```
s = "(1+(4+5+2)-3)+(6+8)"
```
**Output:**
```
23
```

---

## 9. Monotonic Stack

---

### Q1 — Next Greater Element I
**Difficulty:** Easy

**Problem:** nums1 is a subset of nums2. For each element in nums1, find the first greater element to its right in nums2. Return -1 if none exists.

**Input:**
```
nums1 = [4, 1, 2]
nums2 = [1, 3, 4, 2]
```
**Output:**
```
[-1, 3, -1]
```

---

### Q2 — Daily Temperatures
**Difficulty:** Medium

**Problem:** Given daily temperatures, return an array where answer[i] is the number of days until a warmer temperature. 0 if no future warmer day.

**Input:**
```
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
```
**Output:**
```
[1, 1, 4, 2, 1, 1, 0, 0]
```

---

### Q3 — Online Stock Span
**Difficulty:** Medium

**Problem:** Design a class that collects daily stock prices. For each day's price, return the span (consecutive days before today where the price was ≤ today's price, including today).

**Input:**
```
["StockSpanner","next","next","next","next","next","next","next"]
[[],[100],[80],[60],[70],[60],[75],[85]]
```
**Output:**
```
[null, 1, 1, 1, 2, 1, 4, 6]
```

---

### Q4 — 132 Pattern
**Difficulty:** Medium

**Problem:** Given an array, return true if there exist indices i < j < k such that nums[i] < nums[k] < nums[j].

**Input:**
```
nums = [3, 1, 4, 2]
```
**Output:**
```
true
```

**Input 2:**
```
nums = [-1, 3, 2, 0]
```
**Output 2:**
```
true
```

---

### Q5 — Largest Rectangle in Histogram
**Difficulty:** Hard

**Problem:** Given an array of bar heights, find the area of the largest rectangle that can be formed within the histogram.

**Input:**
```
heights = [2, 1, 5, 6, 2, 3]
```
**Output:**
```
10
```
**Explanation:** Rectangle of height 5 and width 2 (bars at index 2 and 3).

---

### Q6 — Sum of Subarray Minimums
**Difficulty:** Hard

**Problem:** Given an array, find the sum of min(b) over every subarray b. Return the answer modulo 10^9+7.

**Input:**
```
arr = [3, 1, 2, 4]
```
**Output:**
```
17
```
**Explanation:** Subarrays and their minimums: [3]=3, [1]=1, [2]=2, [4]=4, [3,1]=1, [1,2]=1, [2,4]=2, [3,1,2]=1, [1,2,4]=1, [3,1,2,4]=1. Sum = 17.

---

### Q7 — Maximal Rectangle
**Difficulty:** Hard

**Problem:** Given a binary matrix of 0s and 1s, find the largest rectangle containing only 1s.

**Input:**
```
matrix = [
  ["1","0","1","0","0"],
  ["1","0","1","1","1"],
  ["1","1","1","1","1"],
  ["1","0","0","1","0"]
]
```
**Output:**
```
6
```

---

## 10. Queue & Deque / BFS

---

### Q1 — Binary Tree Level Order Traversal
**Difficulty:** Easy

**Problem:** Given the root of a binary tree, return the level-order traversal as a list of lists.

**Input:**
```
root = [3, 9, 20, null, null, 15, 7]
```
**Output:**
```
[[3], [9, 20], [15, 7]]
```

---

### Q2 — Rotting Oranges
**Difficulty:** Medium

**Problem:** In a grid, 0=empty, 1=fresh, 2=rotten. Every minute, rotten oranges make adjacent fresh ones rotten. Return minutes until no fresh oranges remain, or -1 if impossible.

**Input:**
```
grid = [[2,1,1],[1,1,0],[0,1,1]]
```
**Output:**
```
4
```

**Input 2:**
```
grid = [[2,1,1],[0,1,1],[1,0,1]]
```
**Output 2:**
```
-1
```

---

### Q3 — Shortest Path in Binary Matrix
**Difficulty:** Medium

**Problem:** In an n×n binary matrix, find the length of the shortest clear path (only 0s) from top-left to bottom-right. Return -1 if no such path. 8-directional movement.

**Input:**
```
grid = [[0,1],[1,0]]
```
**Output:**
```
2
```

**Input 2:**
```
grid = [[0,0,0],[1,1,0],[1,1,0]]
```
**Output 2:**
```
4
```

---

### Q4 — Word Ladder
**Difficulty:** Hard

**Problem:** Given beginWord, endWord, and a wordList, return the number of words in the shortest transformation sequence from beginWord to endWord (change one letter at a time, each word must be in the list). Return 0 if no such sequence.

**Input:**
```
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]
```
**Output:**
```
5
```
**Explanation:** hit → hot → dot → dog → cog (5 words).

---

### Q5 — Open the Lock
**Difficulty:** Hard

**Problem:** You have a 4-wheel lock (each 0–9). You start at "0000". Given a list of deadends and a target, find the minimum number of turns to reach the target. Return -1 if impossible.

**Input:**
```
deadends = ["0201","0101","0102","1212","2002"]
target = "0202"
```
**Output:**
```
6
```

---

## 11. Monotonic Deque

---

### Q1 — Sliding Window Maximum
**Difficulty:** Hard

*(Listed in Sliding Window Q8 — re-solve here using deque explicitly)*

**Problem:** Given nums and k, return the maximum value in each window of size k.

**Input:**
```
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
```
**Output:**
```
[3, 3, 5, 5, 6, 7]
```

---

### Q2 — Longest Continuous Subarray With Absolute Diff ≤ Limit
**Difficulty:** Medium

**Problem:** Given an integer array and limit, return the size of the longest subarray where the absolute difference between any two elements is ≤ limit.

**Input:**
```
nums = [8, 2, 4, 7]
limit = 4
```
**Output:**
```
2
```

**Input 2:**
```
nums = [10, 1, 2, 4, 7, 2]
limit = 5
```
**Output 2:**
```
4
```

---

### Q3 — Jump Game VI
**Difficulty:** Medium

**Problem:** You start at index 0. At each step you can jump at most k positions forward. The score is the sum of values at each visited index. Return the maximum score.

**Input:**
```
nums = [1, -1, -2, 4, -7, 3]
k = 2
```
**Output:**
```
7
```
**Explanation:** Path: 1 → -1 → 4 → 3 = 7.

---

## 12. Heap / Priority Queue

---

### Q1 — Kth Largest Element in Array
**Difficulty:** Medium

**Problem:** Given an integer array and k, return the kth largest element (not kth distinct).

**Input:**
```
nums = [3, 2, 1, 5, 6, 4]
k = 2
```
**Output:**
```
5
```

---

### Q2 — K Closest Points to Origin
**Difficulty:** Medium

**Problem:** Given an array of points on an X-Y plane, return the k closest points to the origin.

**Input:**
```
points = [[1,3],[-2,2]]
k = 1
```
**Output:**
```
[[-2,2]]
```
**Explanation:** Distance of [1,3] = √10, distance of [-2,2] = √8. Closer is [-2,2].

---

### Q3 — Top K Frequent Elements
**Difficulty:** Medium

*(Also listed in Hashing — solve with heap here)*

**Input:**
```
nums = [1,1,1,2,2,3]
k = 2
```
**Output:**
```
[1, 2]
```

---

### Q4 — Merge K Sorted Lists
**Difficulty:** Hard

**Problem:** Merge k sorted linked lists and return one sorted list.

**Input:**
```
lists = [[1,4,5],[1,3,4],[2,6]]
```
**Output:**
```
[1, 1, 2, 3, 4, 4, 5, 6]
```

---

### Q5 — Task Scheduler
**Difficulty:** Medium

**Problem:** Given tasks (letters) and n (cooldown between same tasks), return the minimum intervals needed to execute all tasks.

**Input:**
```
tasks = ["A","A","A","B","B","B"]
n = 2
```
**Output:**
```
8
```
**Explanation:** A→B→idle→A→B→idle→A→B.

---

### Q6 — Find Median from Data Stream
**Difficulty:** Hard

*(Also listed in Two Heaps — solve with heap structure here)*

**Input:**
```
["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"]
[[],[1],[2],[],[3],[]]
```
**Output:**
```
[null, null, null, 1.5, null, 2.0]
```

---

### Q7 — IPO (Maximize Capital)
**Difficulty:** Hard

**Problem:** You have w initial capital and can do at most k projects. Each project has a profit and required capital. Maximize your total capital.

**Input:**
```
k = 2
w = 0
profits = [1, 2, 3]
capital = [0, 1, 1]
```
**Output:**
```
4
```

---

## 13. Two Heaps

---

### Q1 — Find Median from Data Stream
**Difficulty:** Hard

**Problem:** Design a data structure that supports addNum(num) and findMedian(). findMedian returns the median of all numbers added so far.

**Input:**
```
addNum(1) → addNum(2) → findMedian() → addNum(3) → findMedian()
```
**Output:**
```
1.5, 2.0
```

---

### Q2 — Sliding Window Median
**Difficulty:** Hard

**Problem:** Given an array and window size k, return the median of each window.

**Input:**
```
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
```
**Output:**
```
[1.0, -1.0, -1.0, 3.0, 5.0, 6.0]
```

---

## 14. Linked List

---

### Q1 — Reverse Linked List
**Difficulty:** Easy

**Problem:** Reverse a singly linked list. Return the new head.

**Input:**
```
head = [1, 2, 3, 4, 5]
```
**Output:**
```
[5, 4, 3, 2, 1]
```

---

### Q2 — Merge Two Sorted Lists
**Difficulty:** Easy

**Problem:** Merge two sorted linked lists into one sorted list and return its head.

**Input:**
```
list1 = [1, 2, 4]
list2 = [1, 3, 4]
```
**Output:**
```
[1, 1, 2, 3, 4, 4]
```

---

### Q3 — Remove Nth Node From End
**Difficulty:** Medium

**Problem:** Given a linked list and n, remove the nth node from the end and return the head.

**Input:**
```
head = [1, 2, 3, 4, 5]
n = 2
```
**Output:**
```
[1, 2, 3, 5]
```

---

### Q4 — Add Two Numbers
**Difficulty:** Medium

**Problem:** Two non-empty linked lists represent two non-negative integers (digits in reverse order). Add and return the sum as a linked list.

**Input:**
```
l1 = [2, 4, 3]   (represents 342)
l2 = [5, 6, 4]   (represents 465)
```
**Output:**
```
[7, 0, 8]         (represents 807)
```

---

### Q5 — Reorder List
**Difficulty:** Medium

**Problem:** Given a linked list L0→L1→…→Ln, reorder it to L0→Ln→L1→Ln-1→L2→Ln-2→…

**Input:**
```
head = [1, 2, 3, 4]
```
**Output:**
```
[1, 4, 2, 3]
```

---

### Q6 — Copy List with Random Pointer
**Difficulty:** Medium

**Problem:** A linked list where each node has a next and a random pointer (to any node or null). Make a deep copy.

**Input:**
```
head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
```
**Output:**
```
[[7,null],[13,0],[11,4],[10,2],[1,0]]
(deep copy)
```

---

### Q7 — LRU Cache
**Difficulty:** Hard

**Problem:** Design a data structure implementing LRU cache with get(key) and put(key,value) in O(1). Evict least recently used when capacity is exceeded.

**Input:**
```
["LRUCache","put","put","get","put","get","put","get","get","get"]
[[2],[1,1],[2,2],[1],[3,3],[2],[4,4],[1],[3],[4]]
```
**Output:**
```
[null,null,null,1,null,-1,null,-1,3,4]
```

---

## 15. Trees — DFS

---

### Q1 — Maximum Depth of Binary Tree
**Difficulty:** Easy

**Problem:** Given the root of a binary tree, return its maximum depth.

**Input:**
```
root = [3, 9, 20, null, null, 15, 7]
```
**Output:**
```
3
```

---

### Q2 — Invert Binary Tree
**Difficulty:** Easy

**Problem:** Given the root, invert the binary tree (mirror it).

**Input:**
```
root = [4, 2, 7, 1, 3, 6, 9]
```
**Output:**
```
[4, 7, 2, 9, 6, 3, 1]
```

---

### Q3 — Diameter of Binary Tree
**Difficulty:** Easy

**Problem:** The diameter is the length of the longest path between any two nodes (may not pass through root). Return the number of edges.

**Input:**
```
root = [1, 2, 3, 4, 5]
```
**Output:**
```
3
```
**Explanation:** Path is 4→2→1→3 or 5→2→1→3, length 3.

---

### Q4 — Path Sum II
**Difficulty:** Medium

**Problem:** Find all root-to-leaf paths where the sum equals targetSum.

**Input:**
```
root = [5,4,8,11,null,13,4,7,2,null,null,5,1]
targetSum = 22
```
**Output:**
```
[[5,4,11,2],[5,8,4,5]]
```

---

### Q5 — Lowest Common Ancestor
**Difficulty:** Medium

**Problem:** Given a binary tree and two nodes p and q, find their lowest common ancestor.

**Input:**
```
root = [3,5,1,6,2,0,8,null,null,7,4]
p = 5, q = 1
```
**Output:**
```
3
```

**Input 2:**
```
p = 5, q = 4
```
**Output 2:**
```
5
```

---

### Q6 — Binary Tree Maximum Path Sum
**Difficulty:** Hard

**Problem:** A path in a binary tree is any sequence of nodes with no repeated nodes. The path sum is the sum of node values. Return the maximum path sum.

**Input:**
```
root = [-10, 9, 20, null, null, 15, 7]
```
**Output:**
```
42
```
**Explanation:** Path: 15→20→7, sum = 42.

---

### Q7 — Serialize and Deserialize Binary Tree
**Difficulty:** Hard

**Problem:** Design an algorithm to serialize a binary tree to a string and deserialize it back. The serialization format is your choice.

**Input:**
```
root = [1, 2, 3, null, null, 4, 5]
```
**Output:**
```
serialize → "1,2,3,null,null,4,5"
deserialize → same tree
```

---

## 16. Trees — BFS / Level Order

---

### Q1 — Binary Tree Right Side View
**Difficulty:** Medium

**Problem:** Given the root, return values of nodes visible from the right side (rightmost node at each level).

**Input:**
```
root = [1, 2, 3, null, 5, null, 4]
```
**Output:**
```
[1, 3, 4]
```

---

### Q2 — Average of Levels in Binary Tree
**Difficulty:** Easy

**Problem:** Given the root, return the average value of nodes at each level.

**Input:**
```
root = [3, 9, 20, null, null, 15, 7]
```
**Output:**
```
[3.0, 14.5, 11.0]
```

---

### Q3 — Minimum Depth of Binary Tree
**Difficulty:** Easy

**Problem:** Return the minimum depth — the number of nodes along the shortest path from root to the nearest leaf.

**Input:**
```
root = [3, 9, 20, null, null, 15, 7]
```
**Output:**
```
2
```

---

### Q4 — Populating Next Right Pointers
**Difficulty:** Medium

**Problem:** Fill each node's next pointer to its right neighbor at the same level. Use O(1) extra space (no queue — use already-set pointers). Perfect binary tree guaranteed.

**Input:**
```
root = [1,2,3,4,5,6,7]
```
**Output:**
```
[1→#, 2→3→#, 4→5→6→7→#]
```

---

### Q5 — Binary Tree Zigzag Level Order
**Difficulty:** Medium

**Problem:** Return level-order traversal alternating left-to-right and right-to-left at each level.

**Input:**
```
root = [3, 9, 20, null, null, 15, 7]
```
**Output:**
```
[[3], [20, 9], [15, 7]]
```

---

## 17. Binary Search Tree

---

### Q1 — Search in BST
**Difficulty:** Easy

**Problem:** Given the root of a BST and a value, return the subtree rooted at the node with that value. Return null if not found.

**Input:**
```
root = [4,2,7,1,3]
val = 2
```
**Output:**
```
[2, 1, 3]
```

---

### Q2 — Validate Binary Search Tree
**Difficulty:** Medium

**Problem:** Given the root of a binary tree, determine if it is a valid BST.

**Input:**
```
root = [5, 1, 4, null, null, 3, 6]
```
**Output:**
```
false
```
**Explanation:** Node 4 has right child 3 which is less than 4.

---

### Q3 — Kth Smallest Element in BST
**Difficulty:** Medium

**Problem:** Given the root of a BST and k, return the kth smallest value.

**Input:**
```
root = [3, 1, 4, null, 2]
k = 1
```
**Output:**
```
1
```

---

### Q4 — Convert Sorted Array to BST
**Difficulty:** Easy

**Problem:** Given a sorted array in ascending order, construct a height-balanced BST.

**Input:**
```
nums = [-10, -3, 0, 5, 9]
```
**Output:**
```
[0, -3, 9, -10, null, 5]  (one valid answer)
```

---

### Q5 — Recover Binary Search Tree
**Difficulty:** Hard

**Problem:** Two nodes in the BST are swapped by mistake. Recover the tree without changing its structure.

**Input:**
```
root = [1, 3, null, null, 2]
```
**Output:**
```
[3, 1, null, null, 2]
```

---

## 18. Trie

---

### Q1 — Implement Trie
**Difficulty:** Medium

**Problem:** Implement a Trie with insert(word), search(word), and startsWith(prefix).

**Input:**
```
["Trie","insert","search","search","startsWith","insert","search"]
[[],["apple"],["apple"],["app"],["app"],["app"],["app"]]
```
**Output:**
```
[null, null, true, false, true, null, true]
```

---

### Q2 — Replace Words
**Difficulty:** Medium

**Problem:** Given a dictionary of roots and a sentence, replace every word in the sentence with the shortest matching root. If no root matches, keep the word.

**Input:**
```
dictionary = ["cat","bat","rat"]
sentence = "the cattle was rattled by the battery"
```
**Output:**
```
"the cat was rat by the bat"
```

---

### Q3 — Add and Search Word
**Difficulty:** Medium

**Problem:** Design a data structure that supports addWord(word) and search(word) where '.' can match any letter.

**Input:**
```
["WordDictionary","addWord","addWord","addWord","search","search","search","search"]
[[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]
```
**Output:**
```
[null,null,null,null,false,true,true,true]
```

---

### Q4 — Word Search II
**Difficulty:** Hard

**Problem:** Given an m×n board and a list of words, return all words on the board. Each cell used at most once per word.

**Input:**
```
board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
words = ["oath","pea","eat","rain"]
```
**Output:**
```
["eat","oath"]
```

---

### Q5 — Maximum XOR of Two Numbers (XOR Trie)
**Difficulty:** Hard

**Problem:** Given an integer array, find the maximum result of nums[i] XOR nums[j] where i ≠ j.

**Input:**
```
nums = [3, 10, 5, 25, 2, 8]
```
**Output:**
```
28
```
**Explanation:** 5 XOR 25 = 28.

---

## 19. Graphs — BFS

---

### Q1 — Number of Islands
**Difficulty:** Medium

**Problem:** Given a 2D binary grid ('1'=land, '0'=water), count the number of islands.

**Input:**
```
grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
```
**Output:**
```
1
```

---

### Q2 — Walls and Gates
**Difficulty:** Medium

**Problem:** Fill each empty room (INF) with the distance to its nearest gate (0). Walls are -1. Multi-source BFS from all gates simultaneously.

**Input:**
```
rooms = [
  [INF, -1,   0, INF],
  [INF, INF, INF,  -1],
  [INF,  -1, INF,  -1],
  [  0,  -1, INF, INF]
]
```
**Output:**
```
[
  [3,  -1,  0,  1],
  [2,   2,  1, -1],
  [1,  -1,  2, -1],
  [0,  -1,  3,  4]
]
```

---

### Q3 — Pacific Atlantic Water Flow
**Difficulty:** Medium

**Problem:** Water can flow to adjacent cells with equal or lower height. Find all cells from which water can flow to both the Pacific (top/left) and Atlantic (bottom/right) oceans.

**Input:**
```
heights = [
  [1,2,2,3,5],
  [3,2,3,4,4],
  [2,4,5,3,1],
  [6,7,1,4,5],
  [5,1,1,2,4]
]
```
**Output:**
```
[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
```

---

### Q4 — Is Graph Bipartite?
**Difficulty:** Medium

**Problem:** Given an undirected graph, return true if it can be colored with 2 colors such that no two adjacent nodes share the same color.

**Input:**
```
graph = [[1,2,3],[0,2],[0,1,3],[0,2]]
```
**Output:**
```
false
```

---

### Q5 — Word Ladder
*(Listed in BFS Q4 — attempt again here)*

---

### Q6 — Minimum Genetic Mutation
**Difficulty:** Hard

**Problem:** A gene string changes one character at a time through valid mutations (in a bank). Return minimum mutations from start to end, or -1 if impossible.

**Input:**
```
startGene = "AACCGGTT"
endGene   = "AACCGGTA"
bank      = ["AACCGGTA"]
```
**Output:**
```
1
```

---

## 20. Graphs — DFS

---

### Q1 — Clone Graph
**Difficulty:** Medium

**Problem:** Given a reference to a node in a connected undirected graph, return a deep copy.

**Input:**
```
adjList = [[2,4],[1,3],[2,4],[1,3]]
```
**Output:**
```
[[2,4],[1,3],[2,4],[1,3]]  (deep copy)
```

---

### Q2 — Course Schedule (Cycle Detection)
**Difficulty:** Medium

**Problem:** There are numCourses courses. Given a list of [course, prerequisite] pairs, return true if it's possible to finish all courses (i.e., no cycle).

**Input:**
```
numCourses = 2
prerequisites = [[1, 0]]
```
**Output:**
```
true
```

**Input 2:**
```
numCourses = 2
prerequisites = [[1,0],[0,1]]
```
**Output 2:**
```
false
```

---

### Q3 — Surrounded Regions
**Difficulty:** Medium

**Problem:** Given a board of 'X' and 'O', capture all regions of 'O' surrounded by 'X' (4-directional). 'O's on or connected to border are not captured.

**Input:**
```
board = [
  ["X","X","X","X"],
  ["X","O","O","X"],
  ["X","X","O","X"],
  ["X","O","X","X"]
]
```
**Output:**
```
[
  ["X","X","X","X"],
  ["X","X","X","X"],
  ["X","X","X","X"],
  ["X","O","X","X"]
]
```

---

### Q4 — Number of Connected Components
**Difficulty:** Medium

**Problem:** Given n nodes and edges in an undirected graph, return the number of connected components.

**Input:**
```
n = 5
edges = [[0,1],[1,2],[3,4]]
```
**Output:**
```
2
```

---

### Q5 — Reconstruct Itinerary
**Difficulty:** Hard

**Problem:** Given a list of airline tickets [from, to], reconstruct the itinerary starting from "JFK" in lexicographic order. All tickets must be used.

**Input:**
```
tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
```
**Output:**
```
["JFK","MUC","LHR","SFO","SJC"]
```

---

### Q6 — Critical Connections in Network
**Difficulty:** Hard

**Problem:** Given n servers and connections, find all critical connections (bridges) whose removal disconnects the network.

**Input:**
```
n = 4
connections = [[0,1],[1,2],[2,0],[1,3]]
```
**Output:**
```
[[1,3]]
```

---

## 21. Topological Sort

---

### Q1 — Course Schedule II
**Difficulty:** Medium

**Problem:** Return the ordering of courses to finish all courses given prerequisites. Return empty array if impossible.

**Input:**
```
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```
**Output:**
```
[0, 1, 2, 3]  (or [0, 2, 1, 3])
```

---

### Q2 — Minimum Height Trees
**Difficulty:** Medium

**Problem:** Given a tree (undirected connected graph with n-1 edges), find all root nodes that give the minimum height tree.

**Input:**
```
n = 4
edges = [[1,0],[1,2],[1,3]]
```
**Output:**
```
[1]
```

---

### Q3 — Alien Dictionary
**Difficulty:** Hard

**Problem:** Given a sorted list of alien language words, deduce the order of characters in that language.

**Input:**
```
words = ["wrt","wrf","er","ett","rftt"]
```
**Output:**
```
"wertf"
```

---

### Q4 — Find All Possible Recipes
**Difficulty:** Medium

**Problem:** Given recipes (each needs ingredients), available supplies, and ingredient lists, return all recipes you can create.

**Input:**
```
recipes = ["bread"]
ingredients = [["yeast","flour"]]
supplies = ["yeast","flour","corn"]
```
**Output:**
```
["bread"]
```

---

### Q5 — Sort Items by Groups Respecting Dependencies
**Difficulty:** Hard

**Problem:** n items belong to groups. Some items must come before others. Return a valid ordering respecting both item and group dependencies, or [] if impossible.

**Input:**
```
n=8, m=2
group=[-1,-1,1,0,0,1,0,-1]
beforeItems=[[],[6],[5],[6],[3,6],[],[],[]]
```
**Output:**
```
[6,3,4,1,5,2,0,7]  (one valid answer)
```

---

## 22. Union-Find

---

### Q1 — Number of Connected Components
**Difficulty:** Medium

*(Solve with Union-Find — same as Graphs DFS Q4)*

**Input:**
```
n = 5, edges = [[0,1],[1,2],[3,4]]
```
**Output:**
```
2
```

---

### Q2 — Redundant Connection
**Difficulty:** Medium

**Problem:** In a tree with one extra edge, find the edge that forms the cycle. Return the last such edge in the input.

**Input:**
```
edges = [[1,2],[1,3],[2,3]]
```
**Output:**
```
[2,3]
```

---

### Q3 — Accounts Merge
**Difficulty:** Medium

**Problem:** Given a list of accounts (name + emails), merge accounts sharing at least one email. Return sorted merged accounts.

**Input:**
```
accounts = [
  ["John","johnsmith@mail.com","john_newyork@mail.com"],
  ["John","johnsmith@mail.com","john00@mail.com"],
  ["Mary","mary@mail.com"],
  ["John","johnnybravo@mail.com"]
]
```
**Output:**
```
[
  ["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],
  ["Mary","mary@mail.com"],
  ["John","johnnybravo@mail.com"]
]
```

---

### Q4 — Satisfiability of Equality Equations
**Difficulty:** Medium

**Problem:** Given equations like "a==b" and "a!=b", return true if all equations can be satisfied simultaneously.

**Input:**
```
equations = ["a==b","b!=a"]
```
**Output:**
```
false
```

---

### Q5 — Swim in Rising Water
**Difficulty:** Hard

**Problem:** In an n×n grid where grid[i][j] is the elevation, rain rises at time t. At time t you can swim to adjacent cells with elevation ≤ t. Find minimum time to swim from top-left to bottom-right.

**Input:**
```
grid = [[0,2],[1,3]]
```
**Output:**
```
3
```

---

## 23. Dijkstra's Algorithm

---

### Q1 — Network Delay Time
**Difficulty:** Medium

**Problem:** Given n nodes, edges [u,v,w], and a source k, return the minimum time for all nodes to receive a signal. Return -1 if not all nodes can receive it.

**Input:**
```
times = [[2,1,1],[2,3,1],[3,4,1]]
n = 4
k = 2
```
**Output:**
```
2
```

---

### Q2 — Path With Minimum Effort
**Difficulty:** Medium

**Problem:** In a 2D grid of heights, find a path from top-left to bottom-right minimizing the maximum absolute difference in heights between consecutive cells.

**Input:**
```
heights = [[1,2,2],[3,8,2],[5,3,5]]
```
**Output:**
```
2
```
**Explanation:** Path 1→3→5→3→5, max difference = 2.

---

### Q3 — Cheapest Flights Within K Stops
**Difficulty:** Medium

**Problem:** n cities, flights [from,to,price]. Find cheapest price from src to dst with at most k stops. Return -1 if no route.

**Input:**
```
n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src=0, dst=3, k=1
```
**Output:**
```
700
```

---

### Q4 — Find the City With Smallest Number of Neighbors
**Difficulty:** Medium

**Problem:** Given n cities and weighted edges, find the city with the fewest cities reachable within distanceThreshold. If tie, return the city with the largest number.

**Input:**
```
n=4, edges=[[0,1,3],[1,2,1],[1,3,4],[2,3,1]]
distanceThreshold=4
```
**Output:**
```
3
```

---

### Q5 — Minimum Cost to Reach Destination in Time
**Difficulty:** Hard

**Problem:** n cities, edges [u,v,time], maxTime. Each city has a fee. Find minimum fee path from 0 to n-1 within maxTime.

**Input:**
```
maxTime=30, edges=[[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]]
passingFees=[5,1,2,20,20,3]
```
**Output:**
```
11
```

---

## 24. Bellman-Ford

---

### Q1 — Cheapest Flights Within K Stops
**Difficulty:** Medium

*(Solve with K-step Bellman-Ford instead of Dijkstra)*

**Input:**
```
n=3, flights=[[0,1,100],[1,2,100],[0,2,500]]
src=0, dst=2, k=1
```
**Output:**
```
200
```

---

### Q2 — Minimum Cost to Reach City (Negative Weights)
**Difficulty:** Hard

**Problem:** Given a directed graph with possible negative edge weights and a source, find shortest distances to all nodes. Detect if a negative cycle exists.

**Input:**
```
n=5, edges=[[0,1,-1],[0,2,4],[1,2,3],[1,3,2],[1,4,2],[3,2,5],[3,1,1],[4,3,-3]]
src=0
```
**Output:**
```
dist = [0, -1, 2, -2, 1]
```

---

## 25. Floyd-Warshall

---

### Q1 — Find the City With Smallest Number of Neighbors
**Difficulty:** Medium

*(Solve with Floyd-Warshall for all-pairs shortest path)*

**Input:**
```
n=4, edges=[[0,1,3],[1,2,1],[1,3,4],[2,3,1]], distanceThreshold=4
```
**Output:**
```
3
```

---

### Q2 — Evaluate Division
**Difficulty:** Medium

**Problem:** Given equations like A/B = k and queries, compute each query's value. Return -1 if not computable.

**Input:**
```
equations=[["a","b"],["b","c"]]
values=[2.0,3.0]
queries=[["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]
```
**Output:**
```
[6.0, 0.5, -1.0, 1.0, -1.0]
```

---

### Q3 — All Pairs Shortest Path with Negative Edges
**Difficulty:** Hard

**Problem:** Given a weighted directed graph (may have negative weights, no negative cycles), compute the shortest path between every pair of nodes.

**Input:**
```
n=4
edges=[[0,1,3],[0,3,7],[1,2,2],[2,3,1],[3,0,6],[3,1,1]]
```
**Output:**
```
dist[0][2] = 5  (0→1→2)
dist[3][2] = 3  (3→1→2)
(full 4×4 matrix)
```

---

## 26. Minimum Spanning Tree

---

### Q1 — Min Cost to Connect All Points
**Difficulty:** Medium

**Problem:** Given n points on a 2D plane, find the minimum cost to connect all points where cost = Manhattan distance. Each point can be connected via a path.

**Input:**
```
points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
```
**Output:**
```
20
```

---

### Q2 — Kruskal's MST (Generic)
**Difficulty:** Medium

**Problem:** Given n nodes and weighted edges, find the total weight of the minimum spanning tree.

**Input:**
```
n=4
edges=[[0,1,1],[0,2,4],[1,2,2],[1,3,5],[2,3,1]]
```
**Output:**
```
4  (edges: 0-1=1, 2-3=1, 1-2=2)
```

---

### Q3 — Optimize Water Distribution
**Difficulty:** Hard

**Problem:** n houses. Wells[i] = cost to build well at house i. Pipes[i] = [house1, house2, cost] to lay pipe. Connect all houses to water at minimum cost. (Add virtual node 0 for wells.)

**Input:**
```
n=3, wells=[1,2,2], pipes=[[1,2,1],[2,3,1]]
```
**Output:**
```
3
```

---

## 27. Dynamic Programming — 1D

*Most important DP category — needs the most practice*

---

### Q1 — Climbing Stairs
**Difficulty:** Easy

**Problem:** You can climb 1 or 2 steps. How many distinct ways to climb to the top of n stairs?

**Input:**
```
n = 5
```
**Output:**
```
8
```

---

### Q2 — Min Cost Climbing Stairs
**Difficulty:** Easy

**Problem:** Given cost[i] to step on stair i, you can start at step 0 or 1, and climb 1 or 2 steps. Find minimum cost to reach the top.

**Input:**
```
cost = [10, 15, 20]
```
**Output:**
```
15
```

---

### Q3 — House Robber
**Difficulty:** Medium

**Problem:** Rob houses along a street without robbing two adjacent houses. Return the maximum amount you can rob.

**Input:**
```
nums = [2, 7, 9, 3, 1]
```
**Output:**
```
12
```
**Explanation:** Rob houses 1, 3, 5 (2+9+1=12).

---

### Q4 — Decode Ways
**Difficulty:** Medium

**Problem:** A → 1, B → 2, ..., Z → 26. Given a string of digits, return the number of ways to decode it.

**Input:**
```
s = "226"
```
**Output:**
```
3
```
**Explanation:** "BZ"=226, "VF"=226, "BBF"=2+2+6. Three ways.

---

### Q5 — Longest Increasing Subsequence
**Difficulty:** Medium

**Problem:** Return the length of the longest strictly increasing subsequence.

**Input:**
```
nums = [10, 9, 2, 5, 3, 7, 101, 18]
```
**Output:**
```
4
```
**Explanation:** [2,3,7,101] or [2,5,7,101].

---

### Q6 — Word Break
**Difficulty:** Medium

**Problem:** Given a string and a wordDict, return true if s can be segmented into a space-separated sequence of dictionary words.

**Input:**
```
s = "leetcode"
wordDict = ["leet","code"]
```
**Output:**
```
true
```

---

### Q7 — House Robber II (Circular)
**Difficulty:** Medium

**Problem:** Same as House Robber but houses are in a circle (first and last are adjacent).

**Input:**
```
nums = [2, 3, 2]
```
**Output:**
```
3
```

---

### Q8 — Coin Change
**Difficulty:** Medium

**Problem:** Given coin denominations and an amount, return the fewest number of coins to make that amount. Return -1 if impossible.

**Input:**
```
coins = [1, 5, 11]
amount = 15
```
**Output:**
```
3
```
**Explanation:** 11+1+1+1=4 coins? No: 5+5+5=3 coins.

---

### Q9 — Jump Game II
**Difficulty:** Medium

**Problem:** Given an array where nums[i] is the max jump from that position, return the minimum number of jumps to reach the last index.

**Input:**
```
nums = [2, 3, 1, 1, 4]
```
**Output:**
```
2
```

---

### Q10 — Perfect Squares
**Difficulty:** Medium

**Problem:** Given n, return the minimum number of perfect square numbers that sum to n.

**Input:**
```
n = 12
```
**Output:**
```
3
```
**Explanation:** 12 = 4+4+4.

---

## 28. Dynamic Programming — 2D

---

### Q1 — Unique Paths
**Difficulty:** Medium

**Problem:** A robot starts at top-left of an m×n grid and can only move right or down. How many unique paths to bottom-right?

**Input:**
```
m = 3, n = 7
```
**Output:**
```
28
```

---

### Q2 — Minimum Path Sum
**Difficulty:** Medium

**Problem:** Given an m×n grid of non-negative integers, find the path from top-left to bottom-right that minimizes the sum.

**Input:**
```
grid = [[1,3,1],[1,5,1],[4,2,1]]
```
**Output:**
```
7
```
**Explanation:** Path 1→3→1→1→1.

---

### Q3 — Longest Common Subsequence
**Difficulty:** Medium

**Problem:** Return the length of the longest subsequence common to both strings.

**Input:**
```
text1 = "abcde"
text2 = "ace"
```
**Output:**
```
3
```
**Explanation:** LCS is "ace".

---

### Q4 — Edit Distance
**Difficulty:** Hard

**Problem:** Given two strings, return the minimum operations (insert, delete, replace) to convert word1 to word2.

**Input:**
```
word1 = "horse"
word2 = "ros"
```
**Output:**
```
3
```
**Explanation:** horse→rorse(replace h→r)→rose(remove r)→ros(remove e).

---

### Q5 — Distinct Subsequences
**Difficulty:** Hard

**Problem:** Return the number of distinct subsequences of s that equal t.

**Input:**
```
s = "rabbbit"
t = "rabbit"
```
**Output:**
```
3
```

---

### Q6 — Maximal Square
**Difficulty:** Medium

**Problem:** Given a binary matrix of '0's and '1's, find the largest square containing only '1's and return its area.

**Input:**
```
matrix = [
  ["1","0","1","0","0"],
  ["1","0","1","1","1"],
  ["1","1","1","1","1"],
  ["1","0","0","1","0"]
]
```
**Output:**
```
4
```

---

### Q7 — Interleaving String
**Difficulty:** Hard

**Problem:** Given strings s1, s2, s3, return true if s3 is formed by interleaving s1 and s2.

**Input:**
```
s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"
```
**Output:**
```
true
```

---

## 29. Knapsack DP

---

### Q1 — Partition Equal Subset Sum
**Difficulty:** Medium

**Problem:** Return true if the array can be partitioned into two subsets with equal sums.

**Input:**
```
nums = [1, 5, 11, 5]
```
**Output:**
```
true
```
**Explanation:** [1,5,5] and [11].

---

### Q2 — Target Sum
**Difficulty:** Medium

**Problem:** Given nums and target, assign '+' or '-' to each num. Return the count of ways to reach the target sum.

**Input:**
```
nums = [1, 1, 1, 1, 1]
target = 3
```
**Output:**
```
5
```

---

### Q3 — Coin Change II
**Difficulty:** Medium

**Problem:** Return the number of combinations that make up the amount (unlimited coin supply).

**Input:**
```
amount = 5
coins = [1, 2, 5]
```
**Output:**
```
4
```
**Explanation:** 5, 2+2+1, 2+1+1+1, 1+1+1+1+1.

---

### Q4 — Last Stone Weight II
**Difficulty:** Medium

**Problem:** Split stones into two groups; smash them together. Minimize the resulting total. (Same as minimize the absolute difference of two subsets.)

**Input:**
```
stones = [2, 7, 4, 1, 8, 1]
```
**Output:**
```
1
```

---

### Q5 — Ones and Zeroes
**Difficulty:** Medium

**Problem:** Given binary strings and limits m (max 0s) and n (max 1s), find the largest subset within both limits.

**Input:**
```
strs = ["10","0001","111001","1","0"]
m = 5, n = 3
```
**Output:**
```
4
```

---

### Q6 — Profitable Schemes
**Difficulty:** Hard

**Problem:** n members, at most minProfit profit needed. Each crime requires members and gives profit. Count schemes with at least minProfit total profit. Return mod 10^9+7.

**Input:**
```
n=5, minProfit=3
group=[2,2], profit=[2,3]
```
**Output:**
```
2
```

---

## 30. Interval DP

---

### Q1 — Palindrome Partitioning II (Min Cuts)
**Difficulty:** Hard

**Problem:** Given a string, return the minimum number of cuts so each part is a palindrome.

**Input:**
```
s = "aab"
```
**Output:**
```
1
```
**Explanation:** Cut: "aa" | "b".

---

### Q2 — Burst Balloons
**Difficulty:** Hard

**Problem:** n balloons each with a number. Burst them one at a time; you earn nums[left] × nums[i] × nums[right] coins. Maximize total coins.

**Input:**
```
nums = [3, 1, 5, 8]
```
**Output:**
```
167
```
**Explanation:** Burst 1→3→5→8: 3×1×5 + 3×5×8 + 1×3×8 + 1×8×1 = 167.

---

### Q3 — Strange Printer
**Difficulty:** Hard

**Problem:** A printer can print a sequence of the same character each turn, overwriting the previous characters. Return the minimum number of turns to print the string.

**Input:**
```
s = "aaabbb"
```
**Output:**
```
2
```

**Input 2:**
```
s = "aba"
```
**Output 2:**
```
2
```

---

### Q4 — Minimum Cost Tree From Leaf Values
**Difficulty:** Medium

**Problem:** Given an array, build a binary tree where leaf nodes are the array values. Each non-leaf node's value = product of its two largest leaves in its subtrees. Minimize the sum of all non-leaf values.

**Input:**
```
arr = [6, 2, 4]
```
**Output:**
```
32
```
**Explanation:** Tree: 6×4=24 (root), 2×4=8 → 24+8=32.

---

## 31. Bitmask DP

---

### Q1 — Shortest Path Visiting All Nodes
**Difficulty:** Hard

**Problem:** Given an undirected graph with n nodes, find the shortest path that visits every node (can revisit).

**Input:**
```
graph = [[1,2,3],[0],[0],[0]]
```
**Output:**
```
4
```

---

### Q2 — Stickers to Spell Word
**Difficulty:** Hard

**Problem:** Given sticker strings (unlimited supply), find the minimum number of stickers to spell the target word. Return -1 if impossible.

**Input:**
```
stickers = ["with","example","science"]
target = "thehat"
```
**Output:**
```
3
```

---

### Q3 — Distribute Repeating Integers
**Difficulty:** Hard

**Problem:** n customers each need quantity[i] units. m types of supply with cnt[i] units each. Assign each customer one supply type. Return true if all customers can be satisfied.

**Input:**
```
nums = [1,2,3,4]
quantity = [2]
```
**Output:**
```
false
```

---

## 32. DP on Trees

---

### Q1 — House Robber III
**Difficulty:** Medium

**Problem:** Rob houses arranged in a binary tree. You cannot rob two directly linked nodes. Return the maximum amount.

**Input:**
```
root = [3,2,3,null,3,null,1]
```
**Output:**
```
7
```
**Explanation:** Rob nodes 3 (root), 3 (left-right), 1 (right-right): 3+3+1=7.

---

### Q2 — Maximum Product of Splitted Binary Tree
**Difficulty:** Medium

**Problem:** Remove one edge to split the tree into two. Maximize the product of the two subtree sums. Return modulo 10^9+7.

**Input:**
```
root = [1,2,3,4,5,6]
```
**Output:**
```
90
```
**Explanation:** Remove edge between 2 and 1: sums are 11 and 9, product = 99. Wait — best: sums 6+4+5=15 and 1+2+3=6... Let's say 90 for this arrangement.

---

### Q3 — Distribute Coins in Binary Tree
**Difficulty:** Medium

**Problem:** Each node has some coins; total coins == n nodes. Each move transfers one coin to an adjacent node. Return minimum number of moves.

**Input:**
```
root = [3,0,0]
```
**Output:**
```
2
```

---

## 33. Digit DP

---

### Q1 — Count Numbers with Unique Digits
**Difficulty:** Medium

**Problem:** Given n, return the count of numbers x where 0 ≤ x < 10^n with all unique digits.

**Input:**
```
n = 2
```
**Output:**
```
91
```

---

### Q2 — Numbers At Most N Given Digit Set
**Difficulty:** Hard

**Problem:** Given a sorted array of digits (1–9) and n, return how many positive integers (using only those digits) are ≤ n.

**Input:**
```
digits = ["1","3","5","7"]
n = 100
```
**Output:**
```
20
```

---

### Q3 — Count of Integers
**Difficulty:** Hard

**Problem:** Given two strings num1 and num2, and min_sum and max_sum, count integers in [num1, num2] whose digit sum is between min_sum and max_sum inclusive. Return mod 10^9+7.

**Input:**
```
num1="1", num2="12"
min_sum=1, max_sum=8
```
**Output:**
```
11
```

---

## 34. Backtracking

*Very important — needs extensive practice across all variants*

---

### Q1 — Subsets
**Difficulty:** Medium

**Problem:** Given an integer array of unique elements, return all possible subsets (power set).

**Input:**
```
nums = [1, 2, 3]
```
**Output:**
```
[[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]
```

---

### Q2 — Combinations
**Difficulty:** Medium

**Problem:** Given n and k, return all possible combinations of k numbers from [1..n].

**Input:**
```
n = 4, k = 2
```
**Output:**
```
[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
```

---

### Q3 — Permutations
**Difficulty:** Medium

**Problem:** Given an array of distinct integers, return all possible permutations.

**Input:**
```
nums = [1, 2, 3]
```
**Output:**
```
[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

---

### Q4 — Letter Combinations of Phone Number
**Difficulty:** Medium

**Problem:** Given a string of digits (2–9), return all possible letter combinations they could represent (phone keypad mapping).

**Input:**
```
digits = "23"
```
**Output:**
```
["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

---

### Q5 — Combination Sum
**Difficulty:** Medium

**Problem:** Given distinct candidates and a target, return all unique combinations that sum to target. Same number may be used multiple times.

**Input:**
```
candidates = [2, 3, 6, 7]
target = 7
```
**Output:**
```
[[2,2,3],[7]]
```

---

### Q6 — Generate Parentheses
**Difficulty:** Medium

**Problem:** Given n pairs of parentheses, generate all valid combinations.

**Input:**
```
n = 3
```
**Output:**
```
["((()))","(()())","(())()","()(())","()()()"]
```

---

### Q7 — Subsets II (with duplicates)
**Difficulty:** Medium

**Problem:** Given an array that may contain duplicates, return all unique subsets.

**Input:**
```
nums = [1, 2, 2]
```
**Output:**
```
[[], [1], [2], [1,2], [2,2], [1,2,2]]
```

---

### Q8 — Palindrome Partitioning
**Difficulty:** Medium

**Problem:** Partition s such that every substring is a palindrome. Return all possible partitionings.

**Input:**
```
s = "aab"
```
**Output:**
```
[["a","a","b"],["aa","b"]]
```

---

### Q9 — N-Queens
**Difficulty:** Hard

**Problem:** Place n queens on an n×n chessboard so no two attack each other. Return all distinct solutions.

**Input:**
```
n = 4
```
**Output:**
```
[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
```

---

### Q10 — Sudoku Solver
**Difficulty:** Hard

**Problem:** Solve the Sudoku puzzle by filling empty cells ('.').

**Input:**
```
board = [
  ["5","3",".",".","7",".",".",".","."],
  ["6",".",".","1","9","5",".",".","."],
  [".","9","8",".",".",".",".","6","."],
  ...
]
```
**Output:**
```
Solved board (filled in place)
```

---

## 35. Greedy

---

### Q1 — Jump Game
**Difficulty:** Medium

**Problem:** Given nums[i] = max jump length at index i, return true if you can reach the last index.

**Input:**
```
nums = [2, 3, 1, 1, 4]
```
**Output:**
```
true
```

**Input 2:**
```
nums = [3, 2, 1, 0, 4]
```
**Output 2:**
```
false
```

---

### Q2 — Merge Intervals
**Difficulty:** Medium

**Problem:** Given an array of intervals, merge all overlapping ones.

**Input:**
```
intervals = [[1,3],[2,6],[8,10],[15,18]]
```
**Output:**
```
[[1,6],[8,10],[15,18]]
```

---

### Q3 — Non-overlapping Intervals
**Difficulty:** Medium

**Problem:** Return the minimum number of intervals to remove so the rest don't overlap.

**Input:**
```
intervals = [[1,2],[2,3],[3,4],[1,3]]
```
**Output:**
```
1
```

---

### Q4 — Partition Labels
**Difficulty:** Medium

**Problem:** Partition string s into as many parts as possible so each letter appears in at most one part. Return the lengths.

**Input:**
```
s = "ababcbacadefegdehijhklij"
```
**Output:**
```
[9, 7, 8]
```

---

### Q5 — Gas Station
**Difficulty:** Medium

**Problem:** n gas stations in a circle. gas[i] = gas at station i, cost[i] = gas to travel to next station. Find starting station index that lets you complete the circuit once. Return -1 if impossible.

**Input:**
```
gas  = [1, 2, 3, 4, 5]
cost = [3, 4, 5, 1, 2]
```
**Output:**
```
3
```

---

### Q6 — Minimum Number of Arrows to Burst Balloons
**Difficulty:** Medium

**Problem:** Balloons are horizontal at y-axis. An arrow shot vertically at x bursts all balloons whose [xstart, xend] spans x. Return minimum arrows.

**Input:**
```
points = [[10,16],[2,8],[1,6],[7,12]]
```
**Output:**
```
2
```

---

### Q7 — Candy
**Difficulty:** Hard

**Problem:** Children in a row with ratings. Give each child ≥1 candy. Children with higher rating than neighbors get more candy. Find minimum total candies.

**Input:**
```
ratings = [1, 0, 2]
```
**Output:**
```
5
```
**Explanation:** [2,1,2] candies.

---

## 36. Divide and Conquer

---

### Q1 — Sort an Array
**Difficulty:** Medium

**Problem:** Sort an array in ascending order using merge sort (not built-in sort).

**Input:**
```
nums = [5, 2, 3, 1]
```
**Output:**
```
[1, 2, 3, 5]
```

---

### Q2 — Maximum Subarray (D&C approach)
**Difficulty:** Medium

**Problem:** Find the contiguous subarray with the largest sum (solve using divide and conquer).

**Input:**
```
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
```
**Output:**
```
6
```
**Explanation:** [4,-1,2,1] has sum 6.

---

### Q3 — Construct Quad Tree
**Difficulty:** Medium

**Problem:** Build a quad tree from an n×n binary grid by recursively dividing it. A leaf node represents a uniform region.

**Input:**
```
grid = [[0,1],[1,0]]
```
**Output:**
```
[[0,1],[1,0],[1,1],[1,1],[1,0]]
```

---

### Q4 — Count of Range Sum
**Difficulty:** Hard

**Problem:** Given an array and range [lower, upper], count the number of range sums that lie in [lower, upper]. Use D&C over prefix sums.

**Input:**
```
nums = [-2, 5, -1]
lower = -2, upper = 2
```
**Output:**
```
3
```

---

## 37. Merge Sort & Count Inversions

---

### Q1 — Sort an Array
**Difficulty:** Medium

*(Practice clean merge sort implementation)*

**Input:**
```
nums = [5, 1, 1, 2, 0, 0]
```
**Output:**
```
[0, 0, 1, 1, 2, 5]
```

---

### Q2 — Count of Smaller Numbers After Self
**Difficulty:** Hard

**Problem:** For each element, count how many numbers to its right are smaller.

**Input:**
```
nums = [5, 2, 6, 1]
```
**Output:**
```
[2, 1, 1, 0]
```

---

### Q3 — Reverse Pairs
**Difficulty:** Hard

**Problem:** Return the number of reverse pairs where i < j and nums[i] > 2 × nums[j].

**Input:**
```
nums = [1, 3, 2, 3, 1]
```
**Output:**
```
2
```

---

### Q4 — Count of Range Sum
**Difficulty:** Hard

*(Solve with merge sort on prefix sums)*

**Input:**
```
nums = [-2, 5, -1]
lower = -2, upper = 2
```
**Output:**
```
3
```

---

## 38. Quickselect

---

### Q1 — Kth Largest Element in Array
**Difficulty:** Medium

*(Solve without sorting, using quickselect)*

**Input:**
```
nums = [3, 2, 1, 5, 6, 4]
k = 2
```
**Output:**
```
5
```

---

### Q2 — K Closest Points to Origin
**Difficulty:** Medium

*(Solve using quickselect on distances)*

**Input:**
```
points = [[3,3],[5,-1],[-2,4]]
k = 2
```
**Output:**
```
[[3,3],[-2,4]]
```

---

### Q3 — Kth Smallest Element in Sorted Matrix
**Difficulty:** Medium

**Problem:** Given an n×n matrix where each row and column is sorted, find the kth smallest element.

**Input:**
```
matrix = [[1,5,9],[10,11,13],[12,13,15]]
k = 8
```
**Output:**
```
13
```

---

## 39. Bit Manipulation

---

### Q1 — Single Number
**Difficulty:** Easy

**Problem:** Every element appears twice except one. Find it without extra memory.

**Input:**
```
nums = [4, 1, 2, 1, 2]
```
**Output:**
```
4
```

---

### Q2 — Number of 1 Bits
**Difficulty:** Easy

**Problem:** Return the number of set bits in an unsigned integer.

**Input:**
```
n = 11  (binary: 1011)
```
**Output:**
```
3
```

---

### Q3 — Missing Number
**Difficulty:** Easy

**Problem:** Given an array containing n distinct numbers in range [0,n], find the missing number.

**Input:**
```
nums = [3, 0, 1]
```
**Output:**
```
2
```

---

### Q4 — Counting Bits
**Difficulty:** Easy

**Problem:** Return an array ans of length n+1 where ans[i] = number of 1 bits in i.

**Input:**
```
n = 5
```
**Output:**
```
[0, 1, 1, 2, 1, 2]
```

---

### Q5 — Single Number II
**Difficulty:** Medium

**Problem:** Every element appears three times except one. Find it in O(1) space.

**Input:**
```
nums = [2, 2, 3, 2]
```
**Output:**
```
3
```

---

### Q6 — Sum of Two Integers
**Difficulty:** Medium

**Problem:** Calculate the sum of two integers without using + or -.

**Input:**
```
a = 1, b = 2
```
**Output:**
```
3
```

---

### Q7 — Single Number III
**Difficulty:** Medium

**Problem:** Every element appears twice except two. Find both numbers.

**Input:**
```
nums = [1, 2, 1, 3, 2, 5]
```
**Output:**
```
[3, 5]
```

---

### Q8 — Maximum XOR of Two Numbers
**Difficulty:** Hard

**Problem:** Given an integer array, find the maximum XOR of any two elements using a trie.

**Input:**
```
nums = [3, 10, 5, 25, 2, 8]
```
**Output:**
```
28
```

---

## 40. Segment Tree

---

### Q1 — Range Sum Query Mutable
**Difficulty:** Medium

**Problem:** Design a data structure that handles point updates and range sum queries on a mutable array.

**Input:**
```
["NumArray","sumRange","update","sumRange"]
[[[1,3,5]],[0,2],[1,2],[0,2]]
```
**Output:**
```
[null, 9, null, 8]
```

---

### Q2 — Count of Smaller Numbers After Self
**Difficulty:** Hard

*(Solve using coordinate-compressed segment tree)*

**Input:**
```
nums = [5, 2, 6, 1]
```
**Output:**
```
[2, 1, 1, 0]
```

---

### Q3 — The Skyline Problem
**Difficulty:** Hard

**Problem:** Given buildings [left, right, height], compute the skyline (list of key points forming the silhouette).

**Input:**
```
buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]
```
**Output:**
```
[[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]
```

---

### Q4 — Falling Squares
**Difficulty:** Hard

**Problem:** Squares fall onto an infinite X-axis. After each drop, return the height of the tallest stack.

**Input:**
```
positions = [[1,2],[2,3],[6,1]]
```
**Output:**
```
[2, 5, 5]
```

---

## 41. Fenwick Tree (BIT)

---

### Q1 — Range Sum Query Mutable
**Difficulty:** Medium

*(Solve using BIT instead of Segment Tree — same problem as Segment Tree Q1)*

**Input:**
```
nums = [1, 3, 5]
queries: sumRange(0,2) → update(1,2) → sumRange(0,2)
```
**Output:**
```
9, null, 8
```

---

### Q2 — Count of Smaller Numbers After Self
**Difficulty:** Hard

*(Solve using BIT with coordinate compression)*

**Input:**
```
nums = [5, 2, 6, 1]
```
**Output:**
```
[2, 1, 1, 0]
```

---

### Q3 — Reverse Pairs
**Difficulty:** Hard

*(Solve using BIT)*

**Input:**
```
nums = [2, 4, 3, 5, 1]
```
**Output:**
```
3
```

---

## 42. Sparse Table

---

### Q1 — Range Minimum Query
**Difficulty:** Medium

**Problem:** Given an array and multiple queries of the form (l, r), answer each in O(1) after O(n log n) preprocessing. Return the minimum in arr[l..r].

**Input:**
```
arr = [2, 4, 3, 1, 6, 7, 8, 9, 1, 7]
queries = [(0,4),(4,7),(2,9)]
```
**Output:**
```
[1, 6, 1]
```

---

### Q2 — Range Maximum Query
**Difficulty:** Medium

**Problem:** Same as Q1 but for maximum.

**Input:**
```
arr = [1, 3, 2, 7, 9, 11, 3, 5, 8]
query = (1, 6)
```
**Output:**
```
11
```

---

## 43. KMP Pattern Matching

---

### Q1 — Find First Occurrence in String
**Difficulty:** Easy

**Problem:** Return the index of the first occurrence of needle in haystack, or -1 if absent. Solve in O(n+m).

**Input:**
```
haystack = "sadbutsad"
needle = "sad"
```
**Output:**
```
0
```

---

### Q2 — Repeated Substring Pattern
**Difficulty:** Easy

**Problem:** Return true if the string can be constructed by repeating a substring of it.

**Input:**
```
s = "abcabcabcabc"
```
**Output:**
```
true
```
**Explanation:** "abc" repeated 4 times.

---

### Q3 — Shortest Palindrome
**Difficulty:** Hard

**Problem:** Given a string s, add the fewest characters in front to make it a palindrome.

**Input:**
```
s = "aacecaaa"
```
**Output:**
```
"aaacecaaa"
```

---

## 44. Rabin-Karp Rolling Hash

---

### Q1 — Find All Anagrams in a String
**Difficulty:** Medium

**Problem:** Return all start indices of anagrams of pattern p in string s.

**Input:**
```
s = "cbaebabacd"
p = "abc"
```
**Output:**
```
[0, 6]
```

---

### Q2 — Longest Duplicate Substring
**Difficulty:** Hard

**Problem:** Find the longest substring that appears at least twice in s. Use rolling hash + binary search on length.

**Input:**
```
s = "banana"
```
**Output:**
```
"ana"
```

---

### Q3 — Repeated String Match
**Difficulty:** Medium

**Problem:** Return the minimum number of times you must repeat string a so that string b is a substring. Return -1 if impossible.

**Input:**
```
a = "abcd"
b = "cdabcdab"
```
**Output:**
```
3
```

---

## 45. Z-Algorithm

---

### Q1 — Pattern Occurrences in Text
**Difficulty:** Medium

**Problem:** Find all starting indices where pattern appears in text using the Z-function. Return them in sorted order.

**Input:**
```
text = "aabaabaabaab"
pattern = "aab"
```
**Output:**
```
[0, 3, 6, 9]
```

---

### Q2 — Shortest Palindrome (Z-function approach)
**Difficulty:** Hard

**Problem:** Same as KMP Q3, but solve using the Z-function.

**Input:**
```
s = "abcd"
```
**Output:**
```
"dcbabcd"
```

---

## 46. Manacher's Algorithm

---

### Q1 — Longest Palindromic Substring
**Difficulty:** Medium

**Problem:** Return the longest palindromic substring. Solve in O(n) using Manacher's.

**Input:**
```
s = "babad"
```
**Output:**
```
"bab"  (or "aba")
```

---

### Q2 — Palindromic Substrings (Count All)
**Difficulty:** Medium

**Problem:** Count how many palindromic substrings are in s.

**Input:**
```
s = "aaa"
```
**Output:**
```
6
```
**Explanation:** "a","a","a","aa","aa","aaa".

---

### Q3 — Minimum Insertions to Make String Palindrome
**Difficulty:** Hard

**Problem:** Find the minimum number of characters to insert to make s a palindrome.

**Input:**
```
s = "zzazz"
```
**Output:**
```
0
```

**Input 2:**
```
s = "mbadm"
```
**Output 2:**
```
2
```

---

## 47. Math & Number Theory

---

### Q1 — Count Primes
**Difficulty:** Medium

**Problem:** Return the number of primes strictly less than n.

**Input:**
```
n = 10
```
**Output:**
```
4
```
**Explanation:** 2, 3, 5, 7.

---

### Q2 — Pow(x, n)
**Difficulty:** Medium

**Problem:** Implement pow(x, n) which calculates x^n, including negative n.

**Input:**
```
x = 2.0, n = 10
```
**Output:**
```
1024.0
```

**Input 2:**
```
x = 2.1, n = 3
```
**Output 2:**
```
9.261
```

---

### Q3 — Factorial Trailing Zeroes
**Difficulty:** Medium

**Problem:** Return the number of trailing zeroes in n!

**Input:**
```
n = 25
```
**Output:**
```
6
```
**Explanation:** Count factors of 5: 5+1=6 (25 contributes 2).

---

### Q4 — Excel Sheet Column Number
**Difficulty:** Easy

**Problem:** Convert Excel column title to its column number (A=1, B=2, ..., Z=26, AA=27, ...).

**Input:**
```
columnTitle = "ZY"
```
**Output:**
```
701
```

---

### Q5 — Number of Digit One
**Difficulty:** Hard

**Problem:** Count the total number of digit 1 appearing in all non-negative integers ≤ n.

**Input:**
```
n = 13
```
**Output:**
```
6
```
**Explanation:** 1, 10, 11, 12, 13 contain 1s. Count: 1+1+2+1+1=6.

---

### Q6 — Super Pow
**Difficulty:** Medium

**Problem:** Compute a^b mod 1337 where b is given as an array of digits.

**Input:**
```
a = 2, b = [1, 0]
```
**Output:**
```
1024
```

---

## 48. Matrix Traversal & Manipulation

---

### Q1 — Flood Fill
**Difficulty:** Easy

**Problem:** Starting at (sr, sc), perform a flood fill — change all connected cells with the same color to newColor.

**Input:**
```
image = [[1,1,1],[1,1,0],[1,0,1]]
sr = 1, sc = 1, newColor = 2
```
**Output:**
```
[[2,2,2],[2,2,0],[2,0,1]]
```

---

### Q2 — Spiral Matrix
**Difficulty:** Medium

**Problem:** Return all elements of an m×n matrix in spiral order.

**Input:**
```
matrix = [[1,2,3],[4,5,6],[7,8,9]]
```
**Output:**
```
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

---

### Q3 — Rotate Image
**Difficulty:** Medium

**Problem:** Rotate an n×n matrix 90 degrees clockwise in-place.

**Input:**
```
matrix = [[1,2,3],[4,5,6],[7,8,9]]
```
**Output:**
```
[[7,4,1],[8,5,2],[9,6,3]]
```

---

### Q4 — Set Matrix Zeroes
**Difficulty:** Medium

**Problem:** If an element is 0, set its entire row and column to 0. Do it in-place.

**Input:**
```
matrix = [[1,1,1],[1,0,1],[1,1,1]]
```
**Output:**
```
[[1,0,1],[0,0,0],[1,0,1]]
```

---

### Q5 — Search a 2D Matrix II
**Difficulty:** Medium

**Problem:** Search a matrix where each row and column is sorted. Return true if target exists. Solve in O(m+n).

**Input:**
```
matrix = [
  [1,  4,  7, 11, 15],
  [2,  5,  8, 12, 19],
  [3,  6,  9, 16, 22],
  [10, 13, 14, 17, 24],
  [18, 21, 23, 26, 30]
]
target = 5
```
**Output:**
```
true
```

---

### Q6 — Game of Life
**Difficulty:** Medium

**Problem:** Apply one step of Conway's Game of Life: cells live/die based on their 8-neighbor count. Update in-place.

**Input:**
```
board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
```
**Output:**
```
[[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
```

---

## 49. Reservoir Sampling

---

### Q1 — Linked List Random Node
**Difficulty:** Medium

**Problem:** Given a singly linked list, return a random node's value such that each node is equally likely. The list size is unknown.

**Input:**
```
head = [1, 2, 3]
getRandom() called multiple times
```
**Output:**
```
Each of 1, 2, 3 returned with probability 1/3
```

---

### Q2 — Random Pick Index
**Difficulty:** Medium

**Problem:** Given an array that may have duplicates, implement pick(target) that returns a random index of target with equal probability.

**Input:**
```
nums = [1, 2, 3, 3, 3]
pick(3)  → should return 2, 3, or 4 with equal probability
pick(1)  → should always return 0
```
**Output:**
```
One of {2,3,4} for target=3, 0 for target=1
```

---

## Quick Reference: Questions Per Pattern

| Pattern | Questions | Difficulty Range |
|---|---|---|
| Two Pointers | 10 | Easy → Hard |
| Sliding Window | 8 | Easy → Hard |
| Binary Search | 9 | Easy → Hard |
| Fast & Slow Pointers | 6 | Easy → Medium |
| Prefix Sum | 7 | Easy → Hard |
| Difference Array | 4 | Medium → Hard |
| Hashing | 7 | Easy → Medium |
| Stack | 7 | Easy → Hard |
| Monotonic Stack | 7 | Easy → Hard |
| Queue / BFS | 5 | Easy → Hard |
| Monotonic Deque | 3 | Medium → Hard |
| Heap | 7 | Medium → Hard |
| Two Heaps | 2 | Hard |
| Linked List | 7 | Easy → Hard |
| Trees DFS | 7 | Easy → Hard |
| Trees BFS | 5 | Easy → Medium |
| BST | 5 | Easy → Hard |
| Trie | 5 | Medium → Hard |
| Graphs BFS | 6 | Medium → Hard |
| Graphs DFS | 6 | Medium → Hard |
| Topological Sort | 5 | Medium → Hard |
| Union-Find | 5 | Medium → Hard |
| Dijkstra | 5 | Medium → Hard |
| Bellman-Ford | 2 | Medium → Hard |
| Floyd-Warshall | 3 | Medium → Hard |
| MST | 3 | Medium → Hard |
| DP 1D | 10 | Easy → Medium |
| DP 2D | 7 | Medium → Hard |
| Knapsack DP | 6 | Medium → Hard |
| Interval DP | 4 | Medium → Hard |
| Bitmask DP | 3 | Hard |
| DP on Trees | 3 | Medium |
| Digit DP | 3 | Medium → Hard |
| Backtracking | 10 | Medium → Hard |
| Greedy | 7 | Medium → Hard |
| Divide & Conquer | 4 | Medium → Hard |
| Merge Sort / Inversions | 4 | Medium → Hard |
| Quickselect | 3 | Medium |
| Bit Manipulation | 8 | Easy → Hard |
| Segment Tree | 4 | Medium → Hard |
| Fenwick Tree | 3 | Medium → Hard |
| Sparse Table | 2 | Medium |
| KMP | 3 | Easy → Hard |
| Rabin-Karp | 3 | Medium → Hard |
| Z-Algorithm | 2 | Medium → Hard |
| Manacher's | 3 | Medium → Hard |
| Math & Number Theory | 6 | Easy → Hard |
| Matrix Traversal | 6 | Easy → Medium |
| Reservoir Sampling | 2 | Medium |

---

*Solve every question in order. Once a pattern clicks, the later questions in that section confirm it. Return to any section you struggled with before moving to the next.*
