#!/usr/bin/env python3
"""
Generator script for DSA practice repository structure.
Creates rust/ and python/ folders with 49 pattern folders and problem files.
"""

import os
from pathlib import Path

BASE = Path(__file__).parent

# Pattern folders (1-49, excluding 50-52 meta patterns)
PATTERNS = [
    "01-two-pointers", "02-sliding-window", "03-binary-search", "04-fast-slow-pointers",
    "05-prefix-sum", "06-difference-array", "07-hashing", "08-stack", "09-monotonic-stack",
    "10-queue-deque", "11-monotonic-deque", "12-heap", "13-two-heaps", "14-linked-list",
    "15-trees-dfs", "16-trees-bfs", "17-bst", "18-trie", "19-graphs-bfs", "20-graphs-dfs",
    "21-topological-sort", "22-union-find", "23-dijkstra", "24-bellman-ford", "25-floyd-warshall",
    "26-mst", "27-dp-1d", "28-dp-2d", "29-knapsack-dp", "30-interval-dp", "31-bitmask-dp",
    "32-dp-on-trees", "33-digit-dp", "34-backtracking", "35-greedy", "36-divide-conquer",
    "37-merge-sort-inversions", "38-quickselect", "39-bit-manipulation", "40-segment-tree",
    "41-fenwick-tree", "42-sparse-table", "43-kmp", "44-rabin-karp", "45-z-algorithm",
    "46-manacher", "47-math-number-theory", "48-matrix-traversal", "49-reservoir-sampling",
]

# Each entry: (filename, lc_num, name, desc, examples, constraints, py_sig, rust_sig, py_ret, rust_ret)
PROBLEMS = {
    "01-two-pointers": [
        ("two_sum_ii", 167, "Two Sum II - Input Array Is Sorted",
         "Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order, find two numbers such that they add up to a specific target. Return the indices (1-indexed).",
         [("numbers = [2, 7, 11, 15], target = 9", "[1, 2]"), ("numbers = [2, 3, 4], target = 6", "[1, 3]")],
         "2 <= numbers.length <= 3*10^4; -1000 <= numbers[i] <= 1000; Only one valid answer exists",
         "def two_sum(numbers: list[int], target: int) -> list[int]:", "pub fn two_sum(numbers: Vec<i32>, target: i32) -> Vec<i32>"),
        ("three_sum", 15, "3Sum",
         "Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, j != k and nums[i] + nums[j] + nums[k] == 0. Solution set must not contain duplicate triplets.",
         [("nums = [-1, 0, 1, 2, -1, -4]", "[[-1, -1, 2], [-1, 0, 1]]")],
         "3 <= nums.length <= 3000; -10^5 <= nums[i] <= 10^5",
         "def three_sum(nums: list[int]) -> list[list[int]]:", "pub fn three_sum(nums: Vec<i32>) -> Vec<Vec<i32>>"),
        ("container_with_most_water", 11, "Container With Most Water",
         "Given n non-negative integers a1, a2, ..., an where each represents a point at coordinate (i, ai). n vertical lines are drawn such that the two endpoints of the line i are (i, ai) and (i, 0). Find two lines that together with the x-axis form a container that holds the most water.",
         [("height = [1, 8, 6, 2, 5, 4, 8, 3, 7]", "49")],
         "n == height.length; 2 <= n <= 10^5; 0 <= height[i] <= 10^4",
         "def max_area(height: list[int]) -> int:", "pub fn max_area(height: Vec<i32>) -> i32"),
        ("remove_duplicates_sorted", 26, "Remove Duplicates from Sorted Array",
         "Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. Return the number of unique elements.",
         [("nums = [1, 1, 2]", "2, nums = [1, 2, _]")],
         "1 <= nums.length <= 3*10^4; -100 <= nums[i] <= 100; nums is sorted in non-decreasing order",
         "def remove_duplicates(nums: list[int]) -> int:", "pub fn remove_duplicates(nums: &mut Vec<i32>) -> i32"),
        ("valid_palindrome", 125, "Valid Palindrome",
         "Given a string s, return true if it is a palindrome, or false otherwise. Consider only alphanumeric characters and ignore cases.",
         [('s = "A man, a plan, a canal: Panama"', "True"), ('s = "race a car"', "False")],
         "1 <= s.length <= 2*10^5; s consists only of printable ASCII characters",
         "def is_palindrome(s: str) -> bool:", "pub fn is_palindrome(s: String) -> bool"),
    ],
    "02-sliding-window": [
        ("longest_substring_no_repeat", 3, "Longest Substring Without Repeating Characters",
         "Given a string s, find the length of the longest substring without repeating characters.",
         [('s = "abcabcbb"', "3"), ('s = "bbbbb"', "1"), ('s = "pwwkew"', "3")],
         "0 <= s.length <= 5*10^4; s consists of English letters, digits, symbols and spaces",
         "def length_of_longest_substring(s: str) -> int:", "pub fn length_of_longest_substring(s: String) -> i32"),
        ("minimum_window_substring", 76, "Minimum Window Substring",
         "Given two strings s and t, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. Return empty string if no such substring exists.",
         [('s = "ADOBECODEBANC", t = "ABC"', '"BANC"')],
         "1 <= s.length, t.length <= 10^5; s and t consist of uppercase and lowercase English letters",
         "def min_window(s: str, t: str) -> str:", "pub fn min_window(s: String, t: String) -> String"),
        ("permutation_in_string", 567, "Permutation in String",
         "Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.",
         [('s1 = "ab", s2 = "eidbaooo"', "True"), ('s1 = "ab", s2 = "eidboaoo"', "False")],
         "1 <= s1.length, s2.length <= 10^4; s1 and s2 consist of lowercase English letters",
         "def check_inclusion(s1: str, s2: str) -> bool:", "pub fn check_inclusion(s1: String, s2: String) -> bool"),
        ("find_all_anagrams", 438, "Find All Anagrams in a String",
         "Given two strings s and p, return an array of all the start indices of p's anagrams in s.",
         [('s = "cbaebabacd", p = "abc"', "[0, 6]")],
         "1 <= s.length, p.length <= 3*10^4; s and p consist of lowercase English letters",
         "def find_anagrams(s: str, p: str) -> list[int]:", "pub fn find_anagrams(s: String, p: String) -> Vec<i32>"),
        ("fruit_into_baskets", 904, "Fruit Into Baskets",
         "You are picking fruits from a row of trees. You must pick exactly two types of fruits. Starting from any tree, you must pick exactly one fruit from every tree (moving right) until you cannot. Return the maximum number of fruits you can pick.",
         [("fruits = [1, 2, 1]", "3"), ("fruits = [0, 1, 2, 2]", "3")],
         "1 <= fruits.length <= 10^5; 0 <= fruits[i] < fruits.length",
         "def total_fruit(fruits: list[int]) -> int:", "pub fn total_fruit(fruits: Vec<i32>) -> i32"),
    ],
    "03-binary-search": [
        ("binary_search", 704, "Binary Search",
         "Given an array of integers nums which is sorted in ascending order, and an integer target, search target in nums. Return its index if it exists, otherwise -1.",
         [("nums = [-1, 0, 3, 5, 9, 12], target = 9", "4"), ("nums = [-1, 0, 3, 5, 9, 12], target = 2", "-1")],
         "1 <= nums.length <= 10^4; -10^4 < nums[i], target < 10^4; nums is sorted in ascending order",
         "def search(nums: list[int], target: int) -> int:", "pub fn search(nums: Vec<i32>, target: i32) -> i32"),
        ("search_rotated_array", 33, "Search in Rotated Sorted Array",
         "Given the array nums after the possible rotation and an integer target, return the index of target if it is in nums, or -1 if it is not.",
         [("nums = [4, 5, 6, 7, 0, 1, 2], target = 0", "4"), ("nums = [4, 5, 6, 7, 0, 1, 2], target = 3", "-1")],
         "1 <= nums.length <= 5000; -10^4 <= nums[i], target <= 10^4; All values of nums are unique",
         "def search(nums: list[int], target: int) -> int:", "pub fn search(nums: Vec<i32>, target: i32) -> i32"),
        ("find_min_rotated", 153, "Find Minimum in Rotated Sorted Array",
         "Given the sorted rotated array nums of unique elements, return the minimum element of this array.",
         [("nums = [3, 4, 5, 1, 2]", "1"), ("nums = [4, 5, 6, 7, 0, 1, 2]", "0")],
         "1 <= nums.length <= 5000; -5000 <= nums[i] <= 5000; All values are unique",
         "def find_min(nums: list[int]) -> int:", "pub fn find_min(nums: Vec<i32>) -> i32"),
        ("koko_eating_bananas", 875, "Koko Eating Bananas",
         "Koko loves bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will come back in h hours. Koko can decide her bananas-per-hour eating speed k. Return the minimum integer k such that she can eat all bananas within h hours.",
         [("piles = [3, 6, 7, 11], h = 8", "4"), ("piles = [30, 11, 23, 4, 20], h = 5", "30")],
         "1 <= piles.length <= 10^4; piles.length <= h <= 10^9; 1 <= piles[i] <= 10^9",
         "def min_eating_speed(piles: list[int], h: int) -> int:", "pub fn min_eating_speed(piles: Vec<i32>, h: i32) -> i32"),
        ("median_two_sorted_arrays", 4, "Median of Two Sorted Arrays",
         "Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays. The overall run time complexity should be O(log (m+n)).",
         [("nums1 = [1, 3], nums2 = [2]", "2.0"), ("nums1 = [1, 2], nums2 = [3, 4]", "2.5")],
         "nums1.length == m, nums2.length == n; 0 <= m <= 1000, 0 <= n <= 1000; 1 <= m + n <= 2000",
         "def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:", "pub fn find_median_sorted_arrays(nums1: Vec<i32>, nums2: Vec<i32>) -> f64"),
    ],
    "04-fast-slow-pointers": [
        ("linked_list_cycle", 141, "Linked List Cycle",
         "Given head, the head of a linked list, determine if the linked list has a cycle in it. Return true if there is a cycle, false otherwise.",
         [("head = [3, 2, 0, -4], pos = 1", "True")],
         "The number of nodes is in the range [0, 10^4]; -10^5 <= Node.val <= 10^5; pos is -1 or a valid index",
         "def has_cycle(head: Optional[ListNode]) -> bool:", "pub fn has_cycle(head: Option<Box<ListNode>>) -> bool"),
        ("linked_list_cycle_ii", 142, "Linked List Cycle II",
         "Given the head of a linked list, return the node where the cycle begins. If there is no cycle, return null.",
         [("head = [3, 2, 0, -4], pos = 1", "tail connects to node index 1")],
         "The number of nodes is in the range [0, 10^4]; -10^5 <= Node.val <= 10^5",
         "def detect_cycle(head: Optional[ListNode]) -> Optional[ListNode]:", "pub fn detect_cycle(head: Option<Box<ListNode>>) -> Option<Box<ListNode>>"),
        ("middle_of_linked_list", 876, "Middle of the Linked List",
         "Given the head of a singly linked list, return the middle node. If there are two middle nodes, return the second one.",
         [("head = [1, 2, 3, 4, 5]", "[3, 4, 5]"), ("head = [1, 2, 3, 4, 5, 6]", "[4, 5, 6]")],
         "The number of nodes is in the range [1, 100]; 1 <= Node.val <= 100",
         "def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:", "pub fn middle_node(head: Option<Box<ListNode>>) -> Option<Box<ListNode>>"),
        ("palindrome_linked_list", 234, "Palindrome Linked List",
         "Given the head of a singly linked list, return true if it is a palindrome or false otherwise.",
         [("head = [1, 2, 2, 1]", "True"), ("head = [1, 2]", "False")],
         "The number of nodes is in the range [1, 10^5]; 0 <= Node.val <= 9",
         "def is_palindrome(head: Optional[ListNode]) -> bool:", "pub fn is_palindrome(head: Option<Box<ListNode>>) -> bool"),
    ],
    "05-prefix-sum": [
        ("range_sum_query", 303, "Range Sum Query - Immutable",
         "Given an integer array nums, handle multiple queries of the following type: Calculate the sum of the elements of nums between indices left and right inclusive.",
         [("nums = [-2, 0, 3, -5, 2, -1], sumRange(0, 2) = 1, sumRange(2, 5) = -1, sumRange(0, 5) = -3", "1, -1, -3")],
         "1 <= nums.length <= 10^4; -10^5 <= nums[i] <= 10^5; 0 <= left <= right < nums.length",
         "class NumArray: ... def sum_range(self, left: int, right: int) -> int:", "struct NumArray; impl NumArray { pub fn sum_range(&self, left: i32, right: i32) -> i32 }"),
        ("subarray_sum_equals_k", 560, "Subarray Sum Equals K",
         "Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.",
         [("nums = [1, 1, 1], k = 2", "2"), ("nums = [1, 2, 3], k = 3", "2")],
         "1 <= nums.length <= 2*10^4; -1000 <= nums[i] <= 1000; -10^7 <= k <= 10^7",
         "def subarray_sum(nums: list[int], k: int) -> int:", "pub fn subarray_sum(nums: Vec<i32>, k: i32) -> i32"),
        ("product_except_self", 238, "Product of Array Except Self",
         "Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i]. Must run in O(n) time and without using the division operation.",
         [("nums = [1, 2, 3, 4]", "[24, 12, 8, 6]"), ("nums = [-1, 1, 0, -3, 3]", "[0, 0, 9, 0, 0]")],
         "2 <= nums.length <= 10^5; -30 <= nums[i] <= 30",
         "def product_except_self(nums: list[int]) -> list[int]:", "pub fn product_except_self(nums: Vec<i32>) -> Vec<i32>"),
        ("find_pivot_index", 724, "Find Pivot Index",
         "Given an array of integers nums, calculate the pivot index of this array. The pivot index is the index where the sum of all the numbers strictly to the left equals the sum of all numbers strictly to the right. Return -1 if no such index exists.",
         [("nums = [1, 7, 3, 6, 5, 6]", "3"), ("nums = [1, 2, 3]", "-1")],
         "1 <= nums.length <= 10^4; -1000 <= nums[i] <= 1000",
         "def pivot_index(nums: list[int]) -> int:", "pub fn pivot_index(nums: Vec<i32>) -> i32"),
        ("contiguous_array", 525, "Contiguous Array",
         "Given a binary array nums, return the maximum length of a contiguous subarray with an equal number of 0 and 1.",
         [("nums = [0, 1]", "2"), ("nums = [0, 1, 0]", "2")],
         "1 <= nums.length <= 10^5; nums[i] is either 0 or 1",
         "def find_max_length(nums: list[int]) -> int:", "pub fn find_max_length(nums: Vec<i32>) -> i32"),
    ],
    "06-difference-array": [
        ("range_addition", 370, "Range Addition",
         "Assume you have an array of length n initialized with all 0's and are given k update operations. Each operation is represented as a triplet: [startIndex, endIndex, inc]. Return the modified array after all k operations were applied.",
         [("length = 5, updates = [[1, 3, 2], [2, 4, 3], [0, 2, -2]]", "[-2, 0, 3, 5, 3]")],
         "1 <= length <= 10^5; 0 <= updates.length <= 10^4; 0 <= startIndex <= endIndex < length; -10^3 <= inc <= 10^3",
         "def get_modified_array(length: int, updates: list[list[int]]) -> list[int]:", "pub fn get_modified_array(length: i32, updates: Vec<Vec<i32>>) -> Vec<i32>"),
        ("corporate_flight_bookings", 1109, "Corporate Flight Bookings",
         "There are n flights that are labeled from 1 to n. You are given an array of flight bookings. Return an array answer of length n, where answer[i] is the total number of seats reserved for flight i + 1.",
         [("bookings = [[1, 2, 10], [2, 3, 20], [2, 5, 25]], n = 5", "[10, 55, 45, 25, 25]")],
         "1 <= n <= 2*10^4; 1 <= bookings.length <= 2*10^4; bookings[i].length == 3; 1 <= firsti <= lasti <= n; 1 <= seatsi <= 10^4",
         "def corp_flight_bookings(bookings: list[list[int]], n: int) -> list[int]:", "pub fn corp_flight_bookings(bookings: Vec<Vec<i32>>, n: i32) -> Vec<i32>"),
        ("car_pooling", 1094, "Car Pooling",
         "There is a car with capacity empty seats. The vehicle only drives east. Given array trips where trips[i] = [numPassengersi, fromi, toi], return true if it is possible to pick up and drop off all passengers for all the given trips, or false otherwise.",
         [("trips = [[2, 1, 5], [3, 3, 7]], capacity = 4", "False"), ("trips = [[2, 1, 5], [3, 3, 7]], capacity = 5", "True")],
         "1 <= trips.length <= 1000; 1 <= numPassengersi <= 100; 0 <= fromi < toi <= 1000; 1 <= capacity <= 10^5",
         "def car_pooling(trips: list[list[int]], capacity: int) -> bool:", "pub fn car_pooling(trips: Vec<Vec<i32>>, capacity: i32) -> bool"),
    ],
}

# Continue with remaining patterns - using abbreviated format for space
# Format: (filename, lc_num, name, py_sig, rust_sig) - desc/examples/constraints can be minimal
def get_all_problems():
    """Build complete problem set. For patterns not in PROBLEMS, use placeholder problems from doc."""
    all_probs = dict(PROBLEMS)
    
    # 07-hashing
    all_probs["07-hashing"] = [
        ("two_sum", 1, "Two Sum", "def two_sum(nums: list[int], target: int) -> list[int]:", "pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32>"),
        ("group_anagrams", 49, "Group Anagrams", "def group_anagrams(strs: list[str]) -> list[list[str]]:", "pub fn group_anagrams(strs: Vec<String>) -> Vec<Vec<String>>"),
        ("longest_consecutive", 128, "Longest Consecutive Sequence", "def longest_consecutive(nums: list[int]) -> int:", "pub fn longest_consecutive(nums: Vec<i32>) -> i32"),
        ("top_k_frequent", 347, "Top K Frequent Elements", "def top_k_frequent(nums: list[int], k: int) -> list[int]:", "pub fn top_k_frequent(nums: Vec<i32>, k: i32) -> Vec<i32>"),
        ("valid_anagram", 242, "Valid Anagram", "def is_anagram(s: str, t: str) -> bool:", "pub fn is_anagram(s: String, t: String) -> bool"),
    ]
    # 08-stack
    all_probs["08-stack"] = [
        ("valid_parentheses", 20, "Valid Parentheses", "def isValid(s: str) -> bool:", "pub fn is_valid(s: String) -> bool"),
        ("min_stack", 155, "Min Stack", "class MinStack: ...", "struct MinStack; impl MinStack { ... }"),
        ("eval_rpn", 150, "Evaluate Reverse Polish Notation", "def eval_rpn(tokens: list[str]) -> int:", "pub fn eval_rpn(tokens: Vec<String>) -> i32"),
        ("decode_string", 394, "Decode String", "def decode_string(s: str) -> str:", "pub fn decode_string(s: String) -> String"),
        ("asteroid_collision", 735, "Asteroid Collision", "def asteroid_collision(asteroids: list[int]) -> list[int]:", "pub fn asteroid_collision(asteroids: Vec<i32>) -> Vec<i32>"),
    ]
    # 09-monotonic-stack
    all_probs["09-monotonic-stack"] = [
        ("daily_temperatures", 739, "Daily Temperatures", "def daily_temperatures(temperatures: list[int]) -> list[int]:", "pub fn daily_temperatures(temperatures: Vec<i32>) -> Vec<i32>"),
        ("next_greater_element_i", 496, "Next Greater Element I", "def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:", "pub fn next_greater_element(nums1: Vec<i32>, nums2: Vec<i32>) -> Vec<i32>"),
        ("largest_rectangle_histogram", 84, "Largest Rectangle in Histogram", "def largest_rectangle_area(heights: list[int]) -> int:", "pub fn largest_rectangle_area(heights: Vec<i32>) -> i32"),
        ("sum_subarray_minimums", 907, "Sum of Subarray Minimums", "def sum_subarray_mins(arr: list[int]) -> int:", "pub fn sum_subarray_mins(arr: Vec<i32>) -> i32"),
    ]
    # 10-queue-deque
    all_probs["10-queue-deque"] = [
        ("level_order_traversal", 102, "Binary Tree Level Order Traversal", "def level_order(root: Optional[TreeNode]) -> list[list[int]]:", "pub fn level_order(root: Option<Rc<RefCell<TreeNode>>>) -> Vec<Vec<i32>>"),
        ("rotting_oranges", 994, "Rotting Oranges", "def oranges_rotting(grid: list[list[int]]) -> int:", "pub fn oranges_rotting(grid: Vec<Vec<i32>>) -> i32"),
        ("word_ladder", 127, "Word Ladder", "def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:", "pub fn ladder_length(begin_word: String, end_word: String, word_list: Vec<String>) -> i32"),
        ("design_circular_queue", 622, "Design Circular Queue", "class MyCircularQueue: ...", "struct MyCircularQueue; impl MyCircularQueue { ... }"),
    ]
    # 11-monotonic-deque
    all_probs["11-monotonic-deque"] = [
        ("sliding_window_maximum", 239, "Sliding Window Maximum", "def max_sliding_window(nums: list[int], k: int) -> list[int]:", "pub fn max_sliding_window(nums: Vec<i32>, k: i32) -> Vec<i32>"),
        ("jump_game_vi", 1696, "Jump Game VI", "def max_result(nums: list[int], k: int) -> int:", "pub fn max_result(nums: Vec<i32>, k: i32) -> i32"),
        ("longest_continuous_subarray", 1438, "Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit", "def longest_subarray(nums: list[int], limit: int) -> int:", "pub fn longest_subarray(nums: Vec<i32>, limit: i32) -> i32"),
    ]
    # 12-heap
    all_probs["12-heap"] = [
        ("kth_largest", 215, "Kth Largest Element in an Array", "def find_kth_largest(nums: list[int], k: int) -> int:", "pub fn find_kth_largest(nums: Vec<i32>, k: i32) -> i32"),
        ("top_k_frequent", 347, "Top K Frequent Elements", "def top_k_frequent(nums: list[int], k: int) -> list[int]:", "pub fn top_k_frequent(nums: Vec<i32>, k: i32) -> Vec<i32>"),
        ("k_closest_points", 973, "K Closest Points to Origin", "def k_closest(points: list[list[int]], k: int) -> list[list[int]]:", "pub fn k_closest(points: Vec<Vec<i32>>, k: i32) -> Vec<Vec<i32>>"),
        ("merge_k_sorted_lists", 23, "Merge k Sorted Lists", "def merge_k_lists(lists: list[Optional[ListNode]]) -> Optional[ListNode]:", "pub fn merge_k_lists(lists: Vec<Option<Box<ListNode>>>) -> Option<Box<ListNode>>"),
        ("task_scheduler", 621, "Task Scheduler", "def least_interval(tasks: list[str], n: int) -> int:", "pub fn least_interval(tasks: Vec<char>, n: i32) -> i32"),
    ]
    # 13-two-heaps
    all_probs["13-two-heaps"] = [
        ("find_median_data_stream", 295, "Find Median from Data Stream", "class MedianFinder: ...", "struct MedianFinder; impl MedianFinder { ... }"),
        ("sliding_window_median", 480, "Sliding Window Median", "def median_sliding_window(nums: list[int], k: int) -> list[float]:", "pub fn median_sliding_window(nums: Vec<i32>, k: i32) -> Vec<f64>"),
        ("find_median_from_stream", 295, "Find Median from Data Stream (variant)", "def find_median(nums: list[int]) -> float:", "pub fn find_median(nums: Vec<i32>) -> f64"),
    ]
    # 14-linked-list
    all_probs["14-linked-list"] = [
        ("reverse_linked_list", 206, "Reverse Linked List", "def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:", "pub fn reverse_list(head: Option<Box<ListNode>>) -> Option<Box<ListNode>>"),
        ("merge_two_sorted_lists", 21, "Merge Two Sorted Lists", "def merge_two_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:", "pub fn merge_two_lists(list1: Option<Box<ListNode>>, list2: Option<Box<ListNode>>) -> Option<Box<ListNode>>"),
        ("remove_nth_from_end", 19, "Remove Nth Node From End of List", "def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:", "pub fn remove_nth_from_end(head: Option<Box<ListNode>>, n: i32) -> Option<Box<ListNode>>"),
        ("add_two_numbers", 2, "Add Two Numbers", "def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:", "pub fn add_two_numbers(l1: Option<Box<ListNode>>, l2: Option<Box<ListNode>>) -> Option<Box<ListNode>>"),
        ("copy_list_random_pointer", 138, "Copy List with Random Pointer", "def copy_random_list(head: Optional[Node]) -> Optional[Node]:", "pub fn copy_random_list(head: Option<Box<Node>>) -> Option<Box<Node>>"),
    ]
    # 15-trees-dfs
    all_probs["15-trees-dfs"] = [
        ("max_depth", 104, "Maximum Depth of Binary Tree", "def max_depth(root: Optional[TreeNode]) -> int:", "pub fn max_depth(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
        ("diameter_of_binary_tree", 543, "Diameter of Binary Tree", "def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:", "pub fn diameter_of_binary_tree(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
        ("binary_tree_max_path_sum", 124, "Binary Tree Maximum Path Sum", "def max_path_sum(root: Optional[TreeNode]) -> int:", "pub fn max_path_sum(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
        ("lowest_common_ancestor", 236, "Lowest Common Ancestor of a Binary Tree", "def lowest_common_ancestor(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:", "pub fn lowest_common_ancestor(...) -> Option<Rc<RefCell<TreeNode>>>"),
        ("path_sum", 112, "Path Sum", "def has_path_sum(root: Optional[TreeNode], target_sum: int) -> bool:", "pub fn has_path_sum(root: Option<Rc<RefCell<TreeNode>>>, target_sum: i32) -> bool"),
    ]
    # 16-trees-bfs
    all_probs["16-trees-bfs"] = [
        ("level_order_traversal", 102, "Binary Tree Level Order Traversal", "def level_order(root: Optional[TreeNode]) -> list[list[int]]:", "pub fn level_order(root: Option<Rc<RefCell<TreeNode>>>) -> Vec<Vec<i32>>"),
        ("right_side_view", 199, "Binary Tree Right Side View", "def right_side_view(root: Optional[TreeNode]) -> list[int]:", "pub fn right_side_view(root: Option<Rc<RefCell<TreeNode>>>) -> Vec<i32>"),
        ("minimum_depth", 111, "Minimum Depth of Binary Tree", "def min_depth(root: Optional[TreeNode]) -> int:", "pub fn min_depth(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
        ("populate_next_right", 116, "Populating Next Right Pointers in Each Node", "def connect(root: Optional[Node]) -> Optional[Node]:", "pub fn connect(root: Option<Rc<RefCell<Node>>>) -> Option<Rc<RefCell<Node>>>"),
    ]
    # 17-bst
    all_probs["17-bst"] = [
        ("validate_bst", 98, "Validate Binary Search Tree", "def is_valid_bst(root: Optional[TreeNode]) -> bool:", "pub fn is_valid_bst(root: Option<Rc<RefCell<TreeNode>>>) -> bool"),
        ("kth_smallest_bst", 230, "Kth Smallest Element in a BST", "def kth_smallest(root: Optional[TreeNode], k: int) -> int:", "pub fn kth_smallest(root: Option<Rc<RefCell<TreeNode>>>, k: i32) -> i32"),
        ("sorted_array_to_bst", 108, "Convert Sorted Array to BST", "def sorted_array_to_bst(nums: list[int]) -> Optional[TreeNode]:", "pub fn sorted_array_to_bst(nums: Vec<i32>) -> Option<Rc<RefCell<TreeNode>>>"),
        ("bst_iterator", 173, "Binary Search Tree Iterator", "class BSTIterator: ...", "struct BSTIterator; impl BSTIterator { ... }"),
        ("delete_node_bst", 450, "Delete Node in a BST", "def delete_node(root: Optional[TreeNode], key: int) -> Optional[TreeNode]:", "pub fn delete_node(root: Option<Rc<RefCell<TreeNode>>>, key: i32) -> Option<Rc<RefCell<TreeNode>>>"),
    ]
    # 18-trie
    all_probs["18-trie"] = [
        ("implement_trie", 208, "Implement Trie (Prefix Tree)", "class Trie: ...", "struct Trie; impl Trie { ... }"),
        ("add_search_word", 211, "Design Add and Search Words Data Structure", "class WordDictionary: ...", "struct WordDictionary; impl WordDictionary { ... }"),
        ("word_search_ii", 212, "Word Search II", "def find_words(board: list[list[str]], words: list[str]) -> list[str]:", "pub fn find_words(board: Vec<Vec<char>>, words: Vec<String>) -> Vec<String>"),
        ("maximum_xor", 421, "Maximum XOR of Two Numbers in an Array", "def find_maximum_xor(nums: list[int]) -> int:", "pub fn find_maximum_xor(nums: Vec<i32>) -> i32"),
    ]
    # 19-graphs-bfs
    all_probs["19-graphs-bfs"] = [
        ("number_of_islands", 200, "Number of Islands", "def num_islands(grid: list[list[str]]) -> int:", "pub fn num_islands(grid: Vec<Vec<char>>) -> i32"),
        ("rotting_oranges", 994, "Rotting Oranges", "def oranges_rotting(grid: list[list[int]]) -> int:", "pub fn oranges_rotting(grid: Vec<Vec<i32>>) -> i32"),
        ("word_ladder", 127, "Word Ladder", "def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:", "pub fn ladder_length(begin_word: String, end_word: String, word_list: Vec<String>) -> i32"),
        ("clone_graph", 133, "Clone Graph", "def clone_graph(node: Optional[Node]) -> Optional[Node]:", "pub fn clone_graph(node: Option<Rc<RefCell<Node>>>) -> Option<Rc<RefCell<Node>>>"),
        ("is_bipartite", 785, "Is Graph Bipartite?", "def is_bipartite(graph: list[list[int]]) -> bool:", "pub fn is_bipartite(graph: Vec<Vec<i32>>) -> bool"),
    ]
    # 20-graphs-dfs
    all_probs["20-graphs-dfs"] = [
        ("number_of_islands", 200, "Number of Islands", "def num_islands(grid: list[list[str]]) -> int:", "pub fn num_islands(grid: Vec<Vec<char>>) -> i32"),
        ("course_schedule", 207, "Course Schedule", "def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:", "pub fn can_finish(num_courses: i32, prerequisites: Vec<Vec<i32>>) -> bool"),
        ("number_of_connected_components", 323, "Number of Connected Components in an Undirected Graph", "def count_components(n: int, edges: list[list[int]]) -> int:", "pub fn count_components(n: i32, edges: Vec<Vec<i32>>) -> i32"),
        ("surrounded_regions", 130, "Surrounded Regions", "def solve(board: list[list[str]]) -> None:", "pub fn solve(board: &mut Vec<Vec<char>>)"),
        ("accounts_merge", 721, "Accounts Merge", "def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:", "pub fn accounts_merge(accounts: Vec<Vec<String>>) -> Vec<Vec<String>>"),
    ]
    # 21-topological-sort
    all_probs["21-topological-sort"] = [
        ("course_schedule", 207, "Course Schedule", "def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:", "pub fn can_finish(num_courses: i32, prerequisites: Vec<Vec<i32>>) -> bool"),
        ("course_schedule_ii", 210, "Course Schedule II", "def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:", "pub fn find_order(num_courses: i32, prerequisites: Vec<Vec<i32>>) -> Vec<i32>"),
        ("alien_dictionary", 269, "Alien Dictionary", "def alien_order(words: list[str]) -> str:", "pub fn alien_order(words: Vec<String>) -> String"),
        ("minimum_height_trees", 310, "Minimum Height Trees", "def find_min_height_trees(n: int, edges: list[list[int]]) -> list[int]:", "pub fn find_min_height_trees(n: i32, edges: Vec<Vec<i32>>) -> Vec<i32>"),
    ]
    # 22-union-find
    all_probs["22-union-find"] = [
        ("number_of_connected_components", 323, "Number of Connected Components", "def count_components(n: int, edges: list[list[int]]) -> int:", "pub fn count_components(n: i32, edges: Vec<Vec<i32>>) -> i32"),
        ("redundant_connection", 684, "Redundant Connection", "def find_redundant_connection(edges: list[list[int]]) -> list[int]:", "pub fn find_redundant_connection(edges: Vec<Vec<i32>>) -> Vec<i32>"),
        ("accounts_merge", 721, "Accounts Merge", "def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:", "pub fn accounts_merge(accounts: Vec<Vec<String>>) -> Vec<Vec<String>>"),
        ("most_stones_removed", 947, "Most Stones Removed with Same Row or Column", "def remove_stones(stones: list[list[int]]) -> int:", "pub fn remove_stones(stones: Vec<Vec<i32>>) -> i32"),
    ]
    # 23-dijkstra
    all_probs["23-dijkstra"] = [
        ("network_delay_time", 743, "Network Delay Time", "def network_delay_time(times: list[list[int]], n: int, k: int) -> int:", "pub fn network_delay_time(times: Vec<Vec<i32>>, n: i32, k: i32) -> i32"),
        ("path_with_minimum_effort", 1631, "Path With Minimum Effort", "def minimum_effort_path(heights: list[list[int]]) -> int:", "pub fn minimum_effort_path(heights: Vec<Vec<i32>>) -> i32"),
        ("cheapest_flights_k_stops", 787, "Cheapest Flights Within K Stops", "def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:", "pub fn find_cheapest_price(n: i32, flights: Vec<Vec<i32>>, src: i32, dst: i32, k: i32) -> i32"),
    ]
    # 24-bellman-ford
    all_probs["24-bellman-ford"] = [
        ("cheapest_flights_k_stops", 787, "Cheapest Flights Within K Stops", "def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:", "pub fn find_cheapest_price(n: i32, flights: Vec<Vec<i32>>, src: i32, dst: i32, k: i32) -> i32"),
        ("network_delay_time", 743, "Network Delay Time (Bellman-Ford variant)", "def network_delay_time(times: list[list[int]], n: int, k: int) -> int:", "pub fn network_delay_time(times: Vec<Vec<i32>>, n: i32, k: i32) -> i32"),
        ("path_with_minimum_effort", 1631, "Path With Minimum Effort", "def minimum_effort_path(heights: list[list[int]]) -> int:", "pub fn minimum_effort_path(heights: Vec<Vec<i32>>) -> i32"),
    ]
    # 25-floyd-warshall
    all_probs["25-floyd-warshall"] = [
        ("find_city_smallest_neighbors", 1334, "Find the City With the Smallest Number of Neighbors", "def find_the_city(n: int, edges: list[list[int]], distance_threshold: int) -> int:", "pub fn find_the_city(n: i32, edges: Vec<Vec<i32>>, distance_threshold: i32) -> i32"),
        ("evaluate_division", 399, "Evaluate Division", "def calc_equation(equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:", "pub fn calc_equation(equations: Vec<Vec<String>>, values: Vec<f64>, queries: Vec<Vec<String>>) -> Vec<f64>"),
        ("network_delay_time", 743, "Network Delay Time (all-pairs variant)", "def network_delay_time(times: list[list[int]], n: int, k: int) -> int:", "pub fn network_delay_time(times: Vec<Vec<i32>>, n: i32, k: i32) -> i32"),
    ]
    # 26-mst
    all_probs["26-mst"] = [
        ("min_cost_connect_points", 1584, "Min Cost to Connect All Points", "def min_cost_connect_points(points: list[list[int]]) -> int:", "pub fn min_cost_connect_points(points: Vec<Vec<i32>>) -> i32"),
        ("optimize_water_distribution", 1168, "Optimize Water Distribution in a Village", "def min_cost_to_supply_water(n: int, wells: list[int], pipes: list[list[int]]) -> int:", "pub fn min_cost_to_supply_water(n: i32, wells: Vec<i32>, pipes: Vec<Vec<i32>>) -> i32"),
        ("connecting_cities", 1135, "Connecting Cities With Minimum Cost", "def minimum_cost(n: int, connections: list[list[int]]) -> int:", "pub fn minimum_cost(n: i32, connections: Vec<Vec<i32>>) -> i32"),
    ]
    # 27-dp-1d
    all_probs["27-dp-1d"] = [
        ("climbing_stairs", 70, "Climbing Stairs", "def climb_stairs(n: int) -> int:", "pub fn climb_stairs(n: i32) -> i32"),
        ("house_robber", 198, "House Robber", "def rob(nums: list[int]) -> int:", "pub fn rob(nums: Vec<i32>) -> i32"),
        ("coin_change", 322, "Coin Change", "def coin_change(coins: list[int], amount: int) -> int:", "pub fn coin_change(coins: Vec<i32>, amount: i32) -> i32"),
        ("longest_increasing_subsequence", 300, "Longest Increasing Subsequence", "def length_of_lis(nums: list[int]) -> int:", "pub fn length_of_lis(nums: Vec<i32>) -> i32"),
        ("word_break", 139, "Word Break", "def word_break(s: str, word_dict: list[str]) -> bool:", "pub fn word_break(s: String, word_dict: Vec<String>) -> bool"),
    ]
    # 28-dp-2d
    all_probs["28-dp-2d"] = [
        ("longest_common_subsequence", 1143, "Longest Common Subsequence", "def longest_common_subsequence(text1: str, text2: str) -> int:", "pub fn longest_common_subsequence(text1: String, text2: String) -> i32"),
        ("edit_distance", 72, "Edit Distance", "def min_distance(word1: str, word2: str) -> int:", "pub fn min_distance(word1: String, word2: String) -> i32"),
        ("unique_paths", 62, "Unique Paths", "def unique_paths(m: int, n: int) -> int:", "pub fn unique_paths(m: i32, n: i32) -> i32"),
        ("minimum_path_sum", 64, "Minimum Path Sum", "def min_path_sum(grid: list[list[int]]) -> int:", "pub fn min_path_sum(grid: Vec<Vec<i32>>) -> i32"),
        ("maximal_square", 221, "Maximal Square", "def maximal_square(matrix: list[list[str]]) -> int:", "pub fn maximal_square(matrix: Vec<Vec<char>>) -> i32"),
    ]
    # 29-knapsack-dp
    all_probs["29-knapsack-dp"] = [
        ("partition_equal_subset", 416, "Partition Equal Subset Sum", "def can_partition(nums: list[int]) -> bool:", "pub fn can_partition(nums: Vec<i32>) -> bool"),
        ("target_sum", 494, "Target Sum", "def find_target_sum_ways(nums: list[int], target: int) -> int:", "pub fn find_target_sum_ways(nums: Vec<i32>, target: i32) -> i32"),
        ("coin_change_ii", 518, "Coin Change II", "def change(amount: int, coins: list[int]) -> int:", "pub fn change(amount: i32, coins: Vec<i32>) -> i32"),
        ("ones_and_zeroes", 474, "Ones and Zeroes", "def find_max_form(strs: list[str], m: int, n: int) -> int:", "pub fn find_max_form(strs: Vec<String>, m: i32, n: i32) -> i32"),
    ]
    # 30-interval-dp
    all_probs["30-interval-dp"] = [
        ("burst_balloons", 312, "Burst Balloons", "def max_coins(nums: list[int]) -> int:", "pub fn max_coins(nums: Vec<i32>) -> i32"),
        ("min_cost_tree_leaf_values", 1130, "Minimum Cost Tree From Leaf Values", "def mct_from_leaf_values(arr: list[int]) -> int:", "pub fn mct_from_leaf_values(arr: Vec<i32>) -> i32"),
        ("palindrome_partitioning_ii", 132, "Palindrome Partitioning II", "def min_cut(s: str) -> int:", "pub fn min_cut(s: String) -> i32"),
    ]
    # 31-bitmask-dp
    all_probs["31-bitmask-dp"] = [
        ("shortest_path_visiting_all_nodes", 847, "Shortest Path Visiting All Nodes", "def shortest_path_length(graph: list[list[int]]) -> int:", "pub fn shortest_path_length(graph: Vec<Vec<i32>>) -> i32"),
        ("stickers_to_spell_word", 691, "Stickers to Spell Word", "def min_stickers(stickers: list[str], target: str) -> int:", "pub fn min_stickers(stickers: Vec<String>, target: String) -> i32"),
        ("campus_bikes_ii", 1066, "Campus Bikes II", "def assign_bikes(workers: list[list[int]], bikes: list[list[int]]) -> int:", "pub fn assign_bikes(workers: Vec<Vec<i32>>, bikes: Vec<Vec<i32>>) -> i32"),
    ]
    # 32-dp-on-trees
    all_probs["32-dp-on-trees"] = [
        ("house_robber_iii", 337, "House Robber III", "def rob(root: Optional[TreeNode]) -> int:", "pub fn rob(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
        ("binary_tree_max_path_sum", 124, "Binary Tree Maximum Path Sum", "def max_path_sum(root: Optional[TreeNode]) -> int:", "pub fn max_path_sum(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
        ("diameter_of_binary_tree", 543, "Diameter of Binary Tree", "def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:", "pub fn diameter_of_binary_tree(root: Option<Rc<RefCell<TreeNode>>>) -> i32"),
    ]
    # 33-digit-dp
    all_probs["33-digit-dp"] = [
        ("count_numbers_unique_digits", 357, "Count Numbers with Unique Digits", "def count_numbers_with_unique_digits(n: int) -> int:", "pub fn count_numbers_with_unique_digits(n: i32) -> i32"),
        ("numbers_at_most_n", 902, "Numbers At Most N Given Digit Set", "def at_most_n_given_digit_set(digits: list[str], n: int) -> int:", "pub fn at_most_n_given_digit_set(digits: Vec<String>, n: i32) -> i32"),
        ("non_negative_integers", 600, "Non-negative Integers without Consecutive Ones", "def find_integers(n: int) -> int:", "pub fn find_integers(n: i32) -> i32"),
    ]
    # 34-backtracking
    all_probs["34-backtracking"] = [
        ("subsets", 78, "Subsets", "def subsets(nums: list[int]) -> list[list[int]]:", "pub fn subsets(nums: Vec<i32>) -> Vec<Vec<i32>>"),
        ("permutations", 46, "Permutations", "def permute(nums: list[int]) -> list[list[int]]:", "pub fn permute(nums: Vec<i32>) -> Vec<Vec<i32>>"),
        ("combination_sum", 39, "Combination Sum", "def combination_sum(candidates: list[int], target: int) -> list[list[int]]:", "pub fn combination_sum(candidates: Vec<i32>, target: i32) -> Vec<Vec<i32>>"),
        ("n_queens", 51, "N-Queens", "def solve_n_queens(n: int) -> list[list[str]]:", "pub fn solve_n_queens(n: i32) -> Vec<Vec<String>>"),
        ("word_search", 79, "Word Search", "def exist(board: list[list[str]], word: str) -> bool:", "pub fn exist(board: Vec<Vec<char>>, word: String) -> bool"),
        ("generate_parentheses", 22, "Generate Parentheses", "def generate_parenthesis(n: int) -> list[str]:", "pub fn generate_parenthesis(n: i32) -> Vec<String>"),
    ]
    # 35-greedy
    all_probs["35-greedy"] = [
        ("jump_game", 55, "Jump Game", "def can_jump(nums: list[int]) -> bool:", "pub fn can_jump(nums: Vec<i32>) -> bool"),
        ("jump_game_ii", 45, "Jump Game II", "def jump(nums: list[int]) -> int:", "pub fn jump(nums: Vec<i32>) -> i32"),
        ("merge_intervals", 56, "Merge Intervals", "def merge(intervals: list[list[int]]) -> list[list[int]]:", "pub fn merge(intervals: Vec<Vec<i32>>) -> Vec<Vec<i32>>"),
        ("non_overlapping_intervals", 435, "Non-overlapping Intervals", "def erase_overlap_intervals(intervals: list[list[int]]) -> int:", "pub fn erase_overlap_intervals(intervals: Vec<Vec<i32>>) -> i32"),
        ("task_scheduler", 621, "Task Scheduler", "def least_interval(tasks: list[str], n: int) -> int:", "pub fn least_interval(tasks: Vec<char>, n: i32) -> i32"),
    ]
    # 36-divide-conquer
    all_probs["36-divide-conquer"] = [
        ("sort_array", 912, "Sort an Array", "def sort_array(nums: list[int]) -> list[int]:", "pub fn sort_array(nums: Vec<i32>) -> Vec<i32>"),
        ("reverse_pairs", 493, "Reverse Pairs", "def reverse_pairs(nums: list[int]) -> int:", "pub fn reverse_pairs(nums: Vec<i32>) -> i32"),
        ("count_range_sum", 327, "Count of Range Sum", "def count_range_sum(nums: list[int], lower: int, upper: int) -> int:", "pub fn count_range_sum(nums: Vec<i32>, lower: i32, upper: i32) -> i32"),
    ]
    # 37-merge-sort-inversions
    all_probs["37-merge-sort-inversions"] = [
        ("sort_array", 912, "Sort an Array", "def sort_array(nums: list[int]) -> list[int]:", "pub fn sort_array(nums: Vec<i32>) -> Vec<i32>"),
        ("count_smaller_after_self", 315, "Count of Smaller Numbers After Self", "def count_smaller(nums: list[int]) -> list[int]:", "pub fn count_smaller(nums: Vec<i32>) -> Vec<i32>"),
        ("reverse_pairs", 493, "Reverse Pairs", "def reverse_pairs(nums: list[int]) -> int:", "pub fn reverse_pairs(nums: Vec<i32>) -> i32"),
    ]
    # 38-quickselect
    all_probs["38-quickselect"] = [
        ("kth_largest", 215, "Kth Largest Element in an Array", "def find_kth_largest(nums: list[int], k: int) -> int:", "pub fn find_kth_largest(nums: Vec<i32>, k: i32) -> i32"),
        ("k_closest_points", 973, "K Closest Points to Origin", "def k_closest(points: list[list[int]], k: int) -> list[list[int]]:", "pub fn k_closest(points: Vec<Vec<i32>>, k: i32) -> Vec<Vec<i32>>"),
    ]
    # 39-bit-manipulation
    all_probs["39-bit-manipulation"] = [
        ("single_number", 136, "Single Number", "def single_number(nums: list[int]) -> int:", "pub fn single_number(nums: Vec<i32>) -> i32"),
        ("number_of_1_bits", 191, "Number of 1 Bits", "def hamming_weight(n: int) -> int:", "pub fn hamming_weight(n: u32) -> i32"),
        ("missing_number", 268, "Missing Number", "def missing_number(nums: list[int]) -> int:", "pub fn missing_number(nums: Vec<i32>) -> i32"),
        ("counting_bits", 338, "Counting Bits", "def count_bits(n: int) -> list[int]:", "pub fn count_bits(n: i32) -> Vec<i32>"),
        ("maximum_xor", 421, "Maximum XOR of Two Numbers in an Array", "def find_maximum_xor(nums: list[int]) -> int:", "pub fn find_maximum_xor(nums: Vec<i32>) -> i32"),
    ]
    # 40-segment-tree
    all_probs["40-segment-tree"] = [
        ("range_sum_query_mutable", 307, "Range Sum Query - Mutable", "class NumArray: ...", "struct NumArray; impl NumArray { ... }"),
        ("count_smaller_after_self", 315, "Count of Smaller Numbers After Self", "def count_smaller(nums: list[int]) -> list[int]:", "pub fn count_smaller(nums: Vec<i32>) -> Vec<i32>"),
        ("count_range_sum", 327, "Count of Range Sum", "def count_range_sum(nums: list[int], lower: int, upper: int) -> int:", "pub fn count_range_sum(nums: Vec<i32>, lower: i32, upper: i32) -> i32"),
    ]
    # 41-fenwick-tree
    all_probs["41-fenwick-tree"] = [
        ("count_smaller_after_self", 315, "Count of Smaller Numbers After Self", "def count_smaller(nums: list[int]) -> list[int]:", "pub fn count_smaller(nums: Vec<i32>) -> Vec<i32>"),
        ("reverse_pairs", 493, "Reverse Pairs", "def reverse_pairs(nums: list[int]) -> int:", "pub fn reverse_pairs(nums: Vec<i32>) -> i32"),
        ("range_sum_query_mutable", 307, "Range Sum Query - Mutable", "class NumArray: ...", "struct NumArray; impl NumArray { ... }"),
    ]
    # 42-sparse-table
    all_probs["42-sparse-table"] = [
        ("range_minimum_query", 0, "Range Minimum Query (RMQ)", "def rmq(arr: list[int], left: int, right: int) -> int:", "pub fn rmq(arr: &[i32], left: i32, right: i32) -> i32"),
        ("sliding_window_maximum_rmq", 239, "Sliding Window Maximum (RMQ approach)", "def max_sliding_window(nums: list[int], k: int) -> list[int]:", "pub fn max_sliding_window(nums: Vec<i32>, k: i32) -> Vec<i32>"),
        ("range_maximum_query", 0, "Range Maximum Query (RMQ)", "def range_max(arr: list[int], left: int, right: int) -> int:", "pub fn range_max(arr: &[i32], left: i32, right: i32) -> i32"),
    ]
    # 43-kmp
    all_probs["43-kmp"] = [
        ("str_str", 28, "Find the Index of the First Occurrence in a String", "def str_str(haystack: str, needle: str) -> int:", "pub fn str_str(haystack: String, needle: String) -> i32"),
        ("repeated_substring_pattern", 459, "Repeated Substring Pattern", "def repeated_substring_pattern(s: str) -> bool:", "pub fn repeated_substring_pattern(s: String) -> bool"),
    ]
    # 44-rabin-karp
    all_probs["44-rabin-karp"] = [
        ("find_all_anagrams", 438, "Find All Anagrams in a String", "def find_anagrams(s: str, p: str) -> list[int]:", "pub fn find_anagrams(s: String, p: String) -> Vec<i32>"),
        ("longest_duplicate_substring", 1044, "Longest Duplicate Substring", "def longest_duplicate_substring(s: str) -> str:", "pub fn longest_duplicate_substring(s: String) -> String"),
    ]
    # 45-z-algorithm
    all_probs["45-z-algorithm"] = [
        ("str_str", 28, "Find the Index of the First Occurrence in a String", "def str_str(haystack: str, needle: str) -> int:", "pub fn str_str(haystack: String, needle: String) -> i32"),
        ("shortest_palindrome", 214, "Shortest Palindrome", "def shortest_palindrome(s: str) -> str:", "pub fn shortest_palindrome(s: String) -> String"),
        ("repeated_substring_pattern", 459, "Repeated Substring Pattern", "def repeated_substring_pattern(s: str) -> bool:", "pub fn repeated_substring_pattern(s: String) -> bool"),
    ]
    # 46-manacher
    all_probs["46-manacher"] = [
        ("longest_palindromic_substring", 5, "Longest Palindromic Substring", "def longest_palindrome(s: str) -> str:", "pub fn longest_palindrome(s: String) -> String"),
        ("palindromic_substrings", 647, "Palindromic Substrings", "def count_substrings(s: str) -> int:", "pub fn count_substrings(s: String) -> i32"),
    ]
    # 47-math-number-theory
    all_probs["47-math-number-theory"] = [
        ("count_primes", 204, "Count Primes", "def count_primes(n: int) -> int:", "pub fn count_primes(n: i32) -> i32"),
        ("pow_x_n", 50, "Pow(x, n)", "def my_pow(x: float, n: int) -> float:", "pub fn my_pow(x: f64, n: i32) -> f64"),
        ("factorial_trailing_zeroes", 172, "Factorial Trailing Zeroes", "def trailing_zeroes(n: int) -> int:", "pub fn trailing_zeroes(n: i32) -> i32"),
        ("ugly_number_ii", 264, "Ugly Number II", "def nth_ugly_number(n: int) -> int:", "pub fn nth_ugly_number(n: i32) -> i32"),
    ]
    # 48-matrix-traversal
    all_probs["48-matrix-traversal"] = [
        ("spiral_matrix", 54, "Spiral Matrix", "def spiral_order(matrix: list[list[int]]) -> list[int]:", "pub fn spiral_order(matrix: Vec<Vec<i32>>) -> Vec<i32>"),
        ("rotate_image", 48, "Rotate Image", "def rotate(matrix: list[list[int]]) -> None:", "pub fn rotate(matrix: &mut Vec<Vec<i32>>)"),
        ("set_matrix_zeroes", 73, "Set Matrix Zeroes", "def set_zeroes(matrix: list[list[int]]) -> None:", "pub fn set_zeroes(matrix: &mut Vec<Vec<i32>>)"),
        ("number_of_islands", 200, "Number of Islands", "def num_islands(grid: list[list[str]]) -> int:", "pub fn num_islands(grid: Vec<Vec<char>>) -> i32"),
        ("flood_fill", 733, "Flood Fill", "def flood_fill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:", "pub fn flood_fill(image: Vec<Vec<i32>>, sr: i32, sc: i32, color: i32) -> Vec<Vec<i32>>"),
    ]
    # 49-reservoir-sampling
    all_probs["49-reservoir-sampling"] = [
        ("linked_list_random_node", 382, "Linked List Random Node", "class Solution: ... def get_random(self) -> int:", "struct Solution; impl Solution { pub fn get_random(&self) -> i32 }"),
        ("random_pick_index", 398, "Random Pick Index", "class Solution: ... def pick(self, target: int) -> int:", "struct Solution; impl Solution { pub fn pick(&self, target: i32) -> i32 }"),
        ("random_pick_with_weight", 528, "Random Pick with Weight", "class Solution: ... def pick_index(self) -> int:", "struct Solution; impl Solution { pub fn pick_index(&self) -> i32 }"),
    ]
    
    return all_probs


def slug_from_name(name: str) -> str:
    """Convert problem name to URL slug."""
    s = name.lower().replace("'", "").replace("(", "").replace(")", "").replace("?", "")
    s = s.replace(" - ", "-").replace(" ", "-")
    return s


def gen_python_file(prob) -> str:
    if len(prob) >= 8:
        fn, lc, name, desc, examples, constraints, py_sig, rust_sig = prob[0], prob[1], prob[2], prob[3], prob[4], prob[5], prob[6], prob[7]
    else:
        fn, lc, name, py_sig, rust_sig = prob[0], prob[1], prob[2], prob[3], prob[4]
        desc = f"LeetCode {lc}: {name}. See problem link for full description."
        constraints = "See problem on LeetCode"
    
    url = f"https://leetcode.com/problems/{slug_from_name(name)}/" if lc > 0 else "https://leetcode.com/"
    lines = [
        f'"""',
        f"{name} (LeetCode {lc})",
        f"{url}",
        f"",
        f"{desc}",
        f"",
        f"Constraints:",
        f"  {constraints}",
        f'"""',
        "",
        "",
        py_sig,
        "    pass",
    ]
    return "\n".join(lines)


def gen_rust_file(prob) -> str:
    if len(prob) >= 8:
        fn, lc, name, desc, examples, constraints, py_sig, rust_sig = prob[0], prob[1], prob[2], prob[3], prob[4], prob[5], prob[6], prob[7]
    else:
        fn, lc, name, py_sig, rust_sig = prob[0], prob[1], prob[2], prob[3], prob[4]
        desc = f"LeetCode {lc}: {name}. See problem link for full description."
        constraints = "See problem on LeetCode"
    
    url = f"https://leetcode.com/problems/{slug_from_name(name)}/" if lc > 0 else "https://leetcode.com/"
    sig_line = rust_sig.rstrip()
    if not sig_line.endswith("{"):
        sig_line += " {"
    lines = [
        f"// {name} (LeetCode {lc})",
        f"// {url}",
        f"//",
        f"// {desc}",
        f"//",
        f"// Constraints:",
        f"//   {constraints}",
        f"",
        sig_line,
        "    todo!()",
        "}",
    ]
    return "\n".join(lines)


def main():
    all_probs = get_all_problems()
    for lang in ["rust", "python"]:
        for pattern in PATTERNS:
            folder = BASE / lang / pattern
            folder.mkdir(parents=True, exist_ok=True)
            probs = all_probs.get(pattern, [])
            if not probs:
                # Fallback: create 3 placeholder files
                probs = [
                    ("problem_1", 0, "Problem 1", "def solution1():", "pub fn solution1()"),
                    ("problem_2", 0, "Problem 2", "def solution2():", "pub fn solution2()"),
                    ("problem_3", 0, "Problem 3", "def solution3():", "pub fn solution3()"),
                ]
            for p in probs:
                fn = p[0] + (".py" if lang == "python" else ".rs")
                path = folder / fn
                if lang == "python":
                    content = gen_python_file(p)
                else:
                    content = gen_rust_file(p)
                path.write_text(content, encoding="utf-8")
                print(f"Created {path}")
    print("Done!")


if __name__ == "__main__":
    main()
