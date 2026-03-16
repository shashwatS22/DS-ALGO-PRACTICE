#!/usr/bin/env python3
"""
Sync problem files from DSA_Pattern_Questions.md (source of truth) to rust/ and python/.
Creates/updates files with self-contained headers and local test cases.
"""

import ast
import json
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

BASE = Path(__file__).parent
QUESTIONS_FILE = BASE / "DSA_Pattern_Questions.md"
TEST_CASES_PATH = BASE / "test_cases.json"

# Load test cases from JSON; fallback to empty dict if missing
TEST_CASES: dict = {}
if TEST_CASES_PATH.exists():
    try:
        TEST_CASES = json.loads(TEST_CASES_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        pass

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

# Manual overrides for problem name -> file slug
NAME_TO_SLUG = {
    "Two Sum II (Sorted Array)": "two_sum_ii",
    "Remove Duplicates from Sorted Array": "remove_duplicates_sorted",
    "Move Zeroes": "move_zeroes",
    "Squares of a Sorted Array": "squares_of_sorted_array",
    "Trapping Rain Water": "trapping_rain_water",
    "Maximum Average Subarray I": "maximum_average_subarray_i",
    "Permutation in String": "permutation_in_string",
    "Fruit Into Baskets": "fruit_into_baskets",
    "Minimum Window Substring": "minimum_window_substring",
    "3Sum": "three_sum",
    "4Sum": "four_sum",
    "Sort Colors (Dutch National Flag)": "sort_colors",
    "Longest Substring Without Repeating Characters": "longest_substring_no_repeat",
    "Longest Repeating Character Replacement": "longest_repeating_character_replacement",
    "Subarrays with K Different Integers": "subarrays_k_different_integers",
    "Sliding Window Maximum": "sliding_window_maximum",
    "First Bad Version": "first_bad_version",
    "Find First and Last Position": "find_first_last_position",
    "Find Minimum in Rotated Sorted Array": "find_min_rotated",
    "Koko Eating Bananas": "koko_eating_bananas",
    "Capacity To Ship Packages": "capacity_ship_packages",
    "Split Array Largest Sum": "split_array_largest_sum",
    "Median of Two Sorted Arrays": "median_two_sorted_arrays",
    "Middle of the Linked List": "middle_of_linked_list",
    "Linked List Cycle": "linked_list_cycle",
    "Happy Number": "happy_number",
    "Linked List Cycle II (Find Start)": "linked_list_cycle_ii",
    "Find the Duplicate Number": "find_duplicate_number",
    "Palindrome Linked List": "palindrome_linked_list",
    "Range Sum Query": "range_sum_query",
    "Find Pivot Index": "find_pivot_index",
    "Subarray Sum Equals K": "subarray_sum_equals_k",
    "Contiguous Array": "contiguous_array",
    "Subarray Sums Divisible by K": "subarray_sums_divisible_by_k",
    "2D Range Sum Query": "range_sum_query_2d",
    "Number of Submatrices That Sum to Target": "num_submatrix_sum_target",
    "Range Addition": "range_addition",
    "Car Pooling": "car_pooling",
    "Corporate Flight Bookings": "corporate_flight_bookings",
    "Minimum Number of K Consecutive Bit Flips": "min_k_consecutive_bit_flips",
    "Two Sum": "two_sum",
    "Valid Anagram": "valid_anagram",
    "Contains Duplicate": "contains_duplicate",
    "Group Anagrams": "group_anagrams",
    "Longest Consecutive Sequence": "longest_consecutive",
    "Top K Frequent Elements": "top_k_frequent",
    "4Sum II": "four_sum_ii",
    "Valid Parentheses": "valid_parentheses",
    "Min Stack": "min_stack",
    "Evaluate Reverse Polish Notation": "eval_rpn",
    "Decode String": "decode_string",
    "Asteroid Collision": "asteroid_collision",
    "Basic Calculator II": "basic_calculator_ii",
    "Basic Calculator (with parentheses)": "basic_calculator",
    "Next Greater Element I": "next_greater_element_i",
    "Daily Temperatures": "daily_temperatures",
    "Online Stock Span": "online_stock_span",
    "132 Pattern": "pattern_132",
    "Largest Rectangle in Histogram": "largest_rectangle_histogram",
    "Sum of Subarray Minimums": "sum_subarray_minimums",
    "Maximal Rectangle": "maximal_rectangle",
    "Binary Tree Level Order Traversal": "level_order_traversal",
    "Rotting Oranges": "rotting_oranges",
    "Shortest Path in Binary Matrix": "shortest_path_binary_matrix",
    "Word Ladder": "word_ladder",
    "Open the Lock": "open_the_lock",
    "Longest Continuous Subarray With Absolute Diff ≤ Limit": "longest_continuous_subarray",
    "Jump Game VI": "jump_game_vi",
    "Kth Largest Element in Array": "kth_largest",
    "K Closest Points to Origin": "k_closest_points",
    "Merge K Sorted Lists": "merge_k_sorted_lists",
    "Task Scheduler": "task_scheduler",
    "Find Median from Data Stream": "find_median_data_stream",
    "IPO (Maximize Capital)": "ipo",
    "Sliding Window Median": "sliding_window_median",
    "Reverse Linked List": "reverse_linked_list",
    "Merge Two Sorted Lists": "merge_two_sorted_lists",
    "Remove Nth Node From End": "remove_nth_from_end",
    "Add Two Numbers": "add_two_numbers",
    "Reorder List": "reorder_list",
    "Copy List with Random Pointer": "copy_list_random_pointer",
    "LRU Cache": "lru_cache",
    "Maximum Depth of Binary Tree": "max_depth",
    "Invert Binary Tree": "invert_binary_tree",
    "Diameter of Binary Tree": "diameter_of_binary_tree",
    "Path Sum II": "path_sum_ii",
    "Lowest Common Ancestor": "lowest_common_ancestor",
    "Binary Tree Maximum Path Sum": "binary_tree_max_path_sum",
    "Serialize and Deserialize Binary Tree": "serialize_deserialize_binary_tree",
    "Binary Tree Right Side View": "right_side_view",
    "Average of Levels in Binary Tree": "average_of_levels",
    "Minimum Depth of Binary Tree": "minimum_depth",
    "Populating Next Right Pointers": "populate_next_right",
    "Binary Tree Zigzag Level Order": "zigzag_level_order",
    "Search in BST": "search_bst",
    "Validate Binary Search Tree": "validate_bst",
    "Kth Smallest Element in BST": "kth_smallest_bst",
    "Convert Sorted Array to BST": "sorted_array_to_bst",
    "Recover Binary Search Tree": "recover_bst",
    "Implement Trie": "implement_trie",
    "Replace Words": "replace_words",
    "Add and Search Word": "add_search_word",
    "Word Search II": "word_search_ii",
    "Maximum XOR of Two Numbers (XOR Trie)": "maximum_xor",
    "Number of Islands": "number_of_islands",
    "Walls and Gates": "walls_and_gates",
    "Pacific Atlantic Water Flow": "pacific_atlantic_water_flow",
    "Is Graph Bipartite?": "is_bipartite",
    "Minimum Genetic Mutation": "min_genetic_mutation",
    "Clone Graph": "clone_graph",
    "Course Schedule (Cycle Detection)": "course_schedule",
    "Surrounded Regions": "surrounded_regions",
    "Number of Connected Components": "number_of_connected_components",
    "Reconstruct Itinerary": "reconstruct_itinerary",
    "Critical Connections in Network": "critical_connections",
    "Course Schedule II": "course_schedule_ii",
    "Minimum Height Trees": "minimum_height_trees",
    "Alien Dictionary": "alien_dictionary",
    "Find All Possible Recipes": "find_all_recipes",
    "Sort Items by Groups Respecting Dependencies": "sort_items_by_groups",
    "Redundant Connection": "redundant_connection",
    "Accounts Merge": "accounts_merge",
    "Satisfiability of Equality Equations": "equations_possible",
    "Swim in Rising Water": "swim_in_rising_water",
    "Network Delay Time": "network_delay_time",
    "Path With Minimum Effort": "path_with_minimum_effort",
    "Cheapest Flights Within K Stops": "cheapest_flights_k_stops",
    "Find the City With Smallest Number of Neighbors": "find_city_smallest_neighbors",
    "Minimum Cost to Reach Destination in Time": "min_cost_reach_destination_time",
    "Minimum Cost to Reach City (Negative Weights)": "min_cost_city_negative_weights",
    "Evaluate Division": "evaluate_division",
    "All Pairs Shortest Path with Negative Edges": "all_pairs_shortest_path_negative",
    "Min Cost to Connect All Points": "min_cost_connect_points",
    "Kruskal's MST (Generic)": "kruskal_mst",
    "Optimize Water Distribution": "optimize_water_distribution",
    "Climbing Stairs": "climbing_stairs",
    "Min Cost Climbing Stairs": "min_cost_climbing_stairs",
    "House Robber": "house_robber",
    "Decode Ways": "decode_ways",
    "Longest Increasing Subsequence": "longest_increasing_subsequence",
    "Word Break": "word_break",
    "House Robber II (Circular)": "house_robber_ii",
    "Coin Change": "coin_change",
    "Jump Game II": "jump_game_ii",
    "Perfect Squares": "perfect_squares",
    "Unique Paths": "unique_paths",
    "Minimum Path Sum": "minimum_path_sum",
    "Longest Common Subsequence": "longest_common_subsequence",
    "Edit Distance": "edit_distance",
    "Distinct Subsequences": "distinct_subsequences",
    "Maximal Square": "maximal_square",
    "Interleaving String": "interleaving_string",
    "Partition Equal Subset Sum": "partition_equal_subset",
    "Target Sum": "target_sum",
    "Coin Change II": "coin_change_ii",
    "Last Stone Weight II": "last_stone_weight_ii",
    "Ones and Zeroes": "ones_and_zeroes",
    "Profitable Schemes": "profitable_schemes",
    "Palindrome Partitioning II (Min Cuts)": "palindrome_partitioning_ii",
    "Burst Balloons": "burst_balloons",
    "Strange Printer": "strange_printer",
    "Minimum Cost Tree From Leaf Values": "min_cost_tree_leaf_values",
    "Shortest Path Visiting All Nodes": "shortest_path_visiting_all_nodes",
    "Stickers to Spell Word": "stickers_to_spell_word",
    "Distribute Repeating Integers": "distribute_repeating_integers",
    "House Robber III": "house_robber_iii",
    "Maximum Product of Splitted Binary Tree": "max_product_splitted_tree",
    "Distribute Coins in Binary Tree": "distribute_coins",
    "Count Numbers with Unique Digits": "count_numbers_unique_digits",
    "Numbers At Most N Given Digit Set": "numbers_at_most_n",
    "Count of Integers": "count_of_integers",
    "Subsets": "subsets",
    "Combinations": "combinations",
    "Permutations": "permutations",
    "Letter Combinations of Phone Number": "letter_combinations",
    "Combination Sum": "combination_sum",
    "Generate Parentheses": "generate_parentheses",
    "Subsets II (with duplicates)": "subsets_ii",
    "Palindrome Partitioning": "palindrome_partitioning",
    "N-Queens": "n_queens",
    "Sudoku Solver": "sudoku_solver",
    "Jump Game": "jump_game",
    "Merge Intervals": "merge_intervals",
    "Non-overlapping Intervals": "non_overlapping_intervals",
    "Partition Labels": "partition_labels",
    "Gas Station": "gas_station",
    "Minimum Number of Arrows to Burst Balloons": "min_arrows_burst_balloons",
    "Candy": "candy",
    "Sort an Array": "sort_array",
    "Maximum Subarray (D&C approach)": "maximum_subarray",
    "Construct Quad Tree": "construct_quad_tree",
    "Count of Range Sum": "count_range_sum",
    "Count of Smaller Numbers After Self": "count_smaller_after_self",
    "Reverse Pairs": "reverse_pairs",
    "Kth Largest Element in Array": "kth_largest",
    "Kth Smallest Element in Sorted Matrix": "kth_smallest_sorted_matrix",
    "Single Number": "single_number",
    "Number of 1 Bits": "number_of_1_bits",
    "Missing Number": "missing_number",
    "Counting Bits": "counting_bits",
    "Single Number II": "single_number_ii",
    "Sum of Two Integers": "sum_of_two_integers",
    "Single Number III": "single_number_iii",
    "Maximum XOR of Two Numbers": "maximum_xor",
    "Range Sum Query Mutable": "range_sum_query_mutable",
    "The Skyline Problem": "skyline_problem",
    "Falling Squares": "falling_squares",
    "Range Minimum Query": "range_minimum_query",
    "Range Maximum Query": "range_maximum_query",
    "Find First Occurrence in String": "str_str",
    "Repeated Substring Pattern": "repeated_substring_pattern",
    "Shortest Palindrome": "shortest_palindrome",
    "Find All Anagrams in a String": "find_all_anagrams",
    "Longest Duplicate Substring": "longest_duplicate_substring",
    "Repeated String Match": "repeated_string_match",
    "Pattern Occurrences in Text": "pattern_occurrences",
    "Shortest Palindrome (Z-function approach)": "shortest_palindrome",
    "Longest Palindromic Substring": "longest_palindromic_substring",
    "Palindromic Substrings (Count All)": "palindromic_substrings",
    "Minimum Insertions to Make String Palindrome": "min_insertions_palindrome",
    "Count Primes": "count_primes",
    "Pow(x, n)": "pow_x_n",
    "Factorial Trailing Zeroes": "factorial_trailing_zeroes",
    "Excel Sheet Column Number": "excel_sheet_column_number",
    "Number of Digit One": "number_of_digit_one",
    "Super Pow": "super_pow",
    "Flood Fill": "flood_fill",
    "Spiral Matrix": "spiral_matrix",
    "Rotate Image": "rotate_image",
    "Set Matrix Zeroes": "set_matrix_zeroes",
    "Search a 2D Matrix II": "search_2d_matrix_ii",
    "Game of Life": "game_of_life",
    "Linked List Random Node": "linked_list_random_node",
    "Random Pick Index": "random_pick_index",
    "Random Pick with Weight": "random_pick_with_weight",
}

# Expected time and space complexity per problem (from DSA_Patterns_Complete.md)
# Format: slug -> (time_str, space_str)
SLUG_TO_COMPLEXITY: dict[str, tuple[str, str]] = {
    "two_sum_ii": ("O(n)", "O(1)"),
    "valid_palindrome": ("O(n)", "O(1)"),
    "remove_duplicates_sorted": ("O(n)", "O(1)"),
    "move_zeroes": ("O(n)", "O(1)"),
    "squares_of_sorted_array": ("O(n)", "O(n)"),
    "container_with_most_water": ("O(n)", "O(1)"),
    "trapping_rain_water": ("O(n)", "O(1)"),
    "three_sum": ("O(n²)", "O(1)"),
    "four_sum": ("O(n³)", "O(1)"),
    "sort_colors": ("O(n)", "O(1)"),
    "maximum_average_subarray_i": ("O(n)", "O(1)"),
    "longest_substring_no_repeat": ("O(n)", "O(charset)"),
    "minimum_window_substring": ("O(n)", "O(charset)"),
    "permutation_in_string": ("O(n)", "O(charset)"),
    "subarrays_k_different_integers": ("O(n)", "O(k)"),
    "fruit_into_baskets": ("O(n)", "O(1)"),
    "longest_repeating_character_replacement": ("O(n)", "O(1)"),
    "sliding_window_maximum": ("O(n)", "O(k)"),
    "binary_search": ("O(log n)", "O(1)"),
    "search_in_rotated_sorted_array": ("O(log n)", "O(1)"),
    "find_min_rotated": ("O(log n)", "O(1)"),
    "find_first_last_position": ("O(log n)", "O(1)"),
    "first_bad_version": ("O(log n)", "O(1)"),
    "koko_eating_bananas": ("O(n log range)", "O(1)"),
    "capacity_ship_packages": ("O(n log range)", "O(1)"),
    "split_array_largest_sum": ("O(n log range)", "O(1)"),
    "median_two_sorted_arrays": ("O(log(min(m,n)))", "O(1)"),
    "linked_list_cycle": ("O(n)", "O(1)"),
    "linked_list_cycle_ii": ("O(n)", "O(1)"),
    "middle_of_linked_list": ("O(n)", "O(1)"),
    "happy_number": ("O(log n)", "O(1)"),
    "find_duplicate_number": ("O(n)", "O(1)"),
    "palindrome_linked_list": ("O(n)", "O(1)"),
    "range_sum_query": ("O(n) build, O(1) query", "O(n)"),
    "find_pivot_index": ("O(n)", "O(1)"),
    "subarray_sum_equals_k": ("O(n)", "O(n)"),
    "contiguous_array": ("O(n)", "O(n)"),
    "subarray_sums_divisible_by_k": ("O(n)", "O(k)"),
    "range_sum_query_2d": ("O(mn) build, O(1) query", "O(mn)"),
    "num_submatrix_sum_target": ("O(m²n)", "O(mn)"),
    "range_addition": ("O(m+n)", "O(n)"),
    "car_pooling": ("O(n)", "O(max_pos)"),
    "corporate_flight_bookings": ("O(n)", "O(n)"),
    "min_k_consecutive_bit_flips": ("O(n)", "O(1)"),
    "two_sum": ("O(n)", "O(n)"),
    "valid_anagram": ("O(n)", "O(1)"),
    "contains_duplicate": ("O(n)", "O(n)"),
    "group_anagrams": ("O(n·k log k)", "O(n)"),
    "longest_consecutive": ("O(n)", "O(n)"),
    "top_k_frequent": ("O(n log k)", "O(n)"),
    "four_sum_ii": ("O(n²)", "O(n²)"),
    "valid_parentheses": ("O(n)", "O(n)"),
    "min_stack": ("O(1) per op", "O(n)"),
    "eval_rpn": ("O(n)", "O(n)"),
    "decode_string": ("O(n)", "O(n)"),
    "asteroid_collision": ("O(n)", "O(n)"),
    "basic_calculator_ii": ("O(n)", "O(n)"),
    "basic_calculator": ("O(n)", "O(n)"),
    "next_greater_element_i": ("O(n)", "O(n)"),
    "daily_temperatures": ("O(n)", "O(n)"),
    "online_stock_span": ("O(n)", "O(n)"),
    "pattern_132": ("O(n)", "O(n)"),
    "largest_rectangle_histogram": ("O(n)", "O(n)"),
    "sum_subarray_minimums": ("O(n)", "O(n)"),
    "maximal_rectangle": ("O(mn)", "O(n)"),
    "level_order_traversal": ("O(n)", "O(n)"),
    "rotting_oranges": ("O(mn)", "O(mn)"),
    "shortest_path_binary_matrix": ("O(mn)", "O(mn)"),
    "word_ladder": ("O(n·k²)", "O(n)"),
    "open_the_lock": ("O(10⁴)", "O(10⁴)"),
    "longest_continuous_subarray": ("O(n)", "O(k)"),
    "jump_game_vi": ("O(n)", "O(k)"),
    "kth_largest": ("O(n log k)", "O(k)"),
    "k_closest_points": ("O(n log k)", "O(k)"),
    "merge_k_sorted_lists": ("O(n log k)", "O(k)"),
    "task_scheduler": ("O(n)", "O(1)"),
    "find_median_data_stream": ("O(log n) per op", "O(n)"),
    "ipo": ("O(n log n)", "O(n)"),
    "sliding_window_median": ("O(n log k)", "O(k)"),
    "reverse_linked_list": ("O(n)", "O(1)"),
    "merge_two_sorted_lists": ("O(m+n)", "O(1)"),
    "remove_nth_from_end": ("O(n)", "O(1)"),
    "add_two_numbers": ("O(max(m,n))", "O(1)"),
    "reorder_list": ("O(n)", "O(1)"),
    "copy_list_random_pointer": ("O(n)", "O(1)"),
    "lru_cache": ("O(1) per op", "O(capacity)"),
    "number_of_islands": ("O(mn)", "O(mn)"),
    "walls_and_gates": ("O(mn)", "O(mn)"),
    "pacific_atlantic_water_flow": ("O(mn)", "O(mn)"),
    "is_bipartite": ("O(V+E)", "O(V)"),
    "min_genetic_mutation": ("O(n)", "O(n)"),
    "clone_graph": ("O(V+E)", "O(V)"),
    "course_schedule": ("O(V+E)", "O(V)"),
    "surrounded_regions": ("O(mn)", "O(mn)"),
    "number_of_connected_components": ("O(V+E)", "O(V)"),
    "reconstruct_itinerary": ("O(E log E)", "O(V+E)"),
    "critical_connections": ("O(V+E)", "O(V)"),
    "course_schedule_ii": ("O(V+E)", "O(V)"),
    "minimum_height_trees": ("O(V)", "O(V)"),
    "alien_dictionary": ("O(C)", "O(1)"),
    "redundant_connection": ("O(n)", "O(n)"),
    "accounts_merge": ("O(n·k log n)", "O(n)"),
    "equations_possible": ("O(n)", "O(n)"),
    "network_delay_time": ("O((V+E) log V)", "O(V)"),
    "path_with_minimum_effort": ("O(mn log(mn))", "O(mn)"),
    "cheapest_flights_k_stops": ("O(KE)", "O(V)"),
    "find_city_smallest_neighbors": ("O(V³)", "O(V²)"),
    "swim_in_rising_water": ("O(mn log(mn))", "O(mn)"),
    "min_cost_connect_points": ("O(n² log n)", "O(n)"),
    "kruskal_mst": ("O(E log E)", "O(V)"),
    "optimize_water_distribution": ("O(E log E)", "O(V)"),
    "climbing_stairs": ("O(n)", "O(1)"),
    "min_cost_climbing_stairs": ("O(n)", "O(1)"),
    "house_robber": ("O(n)", "O(1)"),
    "decode_ways": ("O(n)", "O(1)"),
    "longest_increasing_subsequence": ("O(n log n)", "O(n)"),
    "word_break": ("O(n²)", "O(n)"),
    "house_robber_ii": ("O(n)", "O(1)"),
    "coin_change": ("O(amount × n)", "O(amount)"),
    "jump_game_ii": ("O(n)", "O(1)"),
    "perfect_squares": ("O(n √n)", "O(n)"),
    "unique_paths": ("O(mn)", "O(mn)"),
    "minimum_path_sum": ("O(mn)", "O(mn)"),
    "longest_common_subsequence": ("O(mn)", "O(mn)"),
    "edit_distance": ("O(mn)", "O(mn)"),
    "partition_equal_subset": ("O(n × sum)", "O(sum)"),
    "target_sum": ("O(n × sum)", "O(sum)"),
    "coin_change_ii": ("O(amount × n)", "O(amount)"),
    "subsets": ("O(n × 2ⁿ)", "O(n)"),
    "combinations": ("O(C(n,k))", "O(k)"),
    "permutations": ("O(n × n!)", "O(n)"),
    "letter_combinations": ("O(4ⁿ)", "O(n)"),
    "combination_sum": ("O(n^(t/m))", "O(t/m)"),
    "generate_parentheses": ("O(4ⁿ/√n)", "O(n)"),
    "subsets_ii": ("O(n × 2ⁿ)", "O(n)"),
    "palindrome_partitioning": ("O(n × 2ⁿ)", "O(n)"),
    "n_queens": ("O(n!)", "O(n)"),
    "sudoku_solver": ("O(9^81)", "O(81)"),
    "jump_game": ("O(n)", "O(1)"),
    "merge_intervals": ("O(n log n)", "O(n)"),
    "non_overlapping_intervals": ("O(n log n)", "O(1)"),
    "partition_labels": ("O(n)", "O(1)"),
    "gas_station": ("O(n)", "O(1)"),
    "single_number": ("O(n)", "O(1)"),
    "number_of_1_bits": ("O(1)", "O(1)"),
    "missing_number": ("O(n)", "O(1)"),
    "counting_bits": ("O(n)", "O(1)"),
    "str_str": ("O(n+m)", "O(m)"),
    "find_all_anagrams": ("O(n)", "O(1)"),
    "longest_palindromic_substring": ("O(n)", "O(n)"),
    "palindromic_substrings": ("O(n²)", "O(1)"),
    "count_primes": ("O(n log log n)", "O(n)"),
    "pow_x_n": ("O(log n)", "O(log n)"),
    "flood_fill": ("O(mn)", "O(mn)"),
    "spiral_matrix": ("O(mn)", "O(mn)"),
    "rotate_image": ("O(n²)", "O(1)"),
    "set_matrix_zeroes": ("O(mn)", "O(1)"),
    "search_2d_matrix_ii": ("O(m+n)", "O(1)"),
}

# Edge cases for pilot problems (01-two-pointers, 02-sliding-window, 03-binary-search)
# Format: slug -> list of (input_dict, expected_output_str)
# input_dict keys match parse_input_output; expected is string parseable by ast.literal_eval or "true"/"false"
EDGE_CASES: dict[str, list[tuple[dict[str, str], str]]] = {
    # 01-two-pointers
    "move_zeroes": [
        ({"nums": "[]"}, "[]"),
        ({"nums": "[1]"}, "[1]"),
        ({"nums": "[0, 1]"}, "[1, 0]"),
        ({"nums": "[0, 0, 0]"}, "[0, 0, 0]"),
        ({"nums": "[1, 2, 3]"}, "[1, 2, 3]"),
    ],
    "two_sum_ii": [
        ({"numbers": "[1, 2]", "target": "3"}, "[1, 2]"),
        ({"numbers": "[1, 2, 3, 4]", "target": "7"}, "[3, 4]"),
    ],
    "valid_palindrome": [
        ({"s": '""'}, "true"),
        ({"s": '"a"'}, "true"),
        ({"s": '"ab"'}, "false"),
    ],
    "remove_duplicates_sorted": [
        ({"nums": "[1]"}, "k = 1, nums = [1, _]"),
        ({"nums": "[1, 2, 3]"}, "k = 3, nums = [1, 2, 3, _, _, _]"),
    ],
    "squares_of_sorted_array": [
        ({"nums": "[0]"}, "[0]"),
        ({"nums": "[-1, 0, 1]"}, "[0, 1, 1]"),
    ],
    "container_with_most_water": [
        ({"height": "[1, 1]"}, "1"),
        ({"height": "[1, 2, 1]"}, "2"),
    ],
    "three_sum": [
        ({"nums": "[]"}, "[]"),
        ({"nums": "[0, 0, 0]"}, "[[0, 0, 0]]"),
    ],
    "sort_colors": [
        ({"nums": "[0]"}, "[0]"),
        ({"nums": "[1, 0]"}, "[0, 1]"),
        ({"nums": "[1, 1, 1]"}, "[1, 1, 1]"),
    ],
    "trapping_rain_water": [
        ({"height": "[1]"}, "0"),
        ({"height": "[1, 2, 1]"}, "0"),
    ],
    "four_sum": [
        ({"nums": "[1, 0, -1, 0]", "target": "0"}, "[[-1, 0, 0, 1]]"),
    ],
    # 02-sliding-window
    "maximum_average_subarray_i": [
        ({"nums": "[1]", "k": "1"}, "1.0"),
        ({"nums": "[1, 2, 3]", "k": "3"}, "2.0"),
    ],
    "longest_substring_no_repeat": [
        ({"s": '""'}, "0"),
        ({"s": '"a"'}, "1"),
        ({"s": '"aa"'}, "1"),
    ],
    "permutation_in_string": [
        ({"s1": '"a"', "s2": '"a"'}, "true"),
        ({"s1": '"ab"', "s2": '"a"'}, "false"),
    ],
    "fruit_into_baskets": [
        ({"fruits": "[1]"}, "1"),
        ({"fruits": "[1, 1, 1]"}, "3"),
    ],
    "longest_repeating_character_replacement": [
        ({"s": '"A"', "k": "0"}, "1"),
        ({"s": '"AB"', "k": "1"}, "2"),
    ],
    "sliding_window_maximum": [
        ({"nums": "[1, 2]", "k": "2"}, "[2]"),
        ({"nums": "[1, 2, 3]", "k": "3"}, "[3]"),
    ],
    # 03-binary-search
    "binary_search": [
        ({"nums": "[5]", "target": "5"}, "0"),
        ({"nums": "[5]", "target": "3"}, "-1"),
        ({"nums": "[1, 2, 3]", "target": "1"}, "0"),
        ({"nums": "[1, 2, 3]", "target": "3"}, "2"),
        ({"nums": "[1, 2, 4]", "target": "3"}, "-1"),
    ],
    "find_first_last_position": [
        ({"nums": "[5]", "target": "5"}, "[0, 0]"),
        ({"nums": "[1, 2, 3]", "target": "4"}, "[-1, -1]"),
    ],
    "find_min_rotated": [
        ({"nums": "[1]"}, "1"),
        ({"nums": "[2, 1]"}, "1"),
    ],
    "search_in_rotated_sorted_array": [
        ({"nums": "[1]", "target": "1"}, "0"),
        ({"nums": "[1]", "target": "0"}, "-1"),
    ],
    "koko_eating_bananas": [
        ({"piles": "[1]", "h": "1"}, "1"),
        ({"piles": "[3, 6, 7, 11]", "h": "4"}, "11"),
    ],
    "capacity_ship_packages": [
        ({"weights": "[1]", "days": "1"}, "1"),
        ({"weights": "[1, 2, 3]", "days": "3"}, "3"),
    ],
    "split_array_largest_sum": [
        ({"nums": "[1]", "m": "1"}, "1"),
        ({"nums": "[1, 2]", "m": "2"}, "2"),
    ],
    "median_two_sorted_arrays": [
        ({"nums1": "[1]", "nums2": "[]"}, "1.0"),
    ],
}


@dataclass
class ProblemBlock:
    """Parsed problem block from DSA_Pattern_Questions.md."""
    name: str
    difficulty: str = ""
    problem: str = ""
    examples: list[tuple[str, str]] = field(default_factory=list)  # (input_block, output_block)
    explanation: str = ""
    constraints: str = ""
    time_complexity: str = ""
    space_complexity: str = ""


def name_to_slug(name: str) -> str:
    """Convert problem name to file slug."""
    if name in NAME_TO_SLUG:
        return NAME_TO_SLUG[name]
    s = re.sub(r"\s*\([^)]*\)\s*", " ", name).strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s\-]+", "_", s).lower()
    s = re.sub(r"_+", "_", s).strip("_")
    return s or "problem"


def parse_problem_blocks() -> dict[int, list[ProblemBlock]]:
    """Parse DSA_Pattern_Questions.md and return {pattern_num: [ProblemBlock]}."""
    content = QUESTIONS_FILE.read_text(encoding="utf-8")
    result: dict[int, list[ProblemBlock]] = {}
    current_pattern = None
    i = 0
    lines = content.splitlines()
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^## (\d+)\.\s+", line)
        if m:
            current_pattern = int(m.group(1))
            i += 1
            continue
        q = re.match(r"^### Q\d+ — (.+)$", line)
        if q and current_pattern is not None and current_pattern <= 49:
            name = q.group(1).strip()
            block_lines = [line]
            i += 1
            while i < len(lines) and not re.match(r"^### Q\d+ — ", lines[i]) and not re.match(r"^## \d+\.", lines[i]):
                block_lines.append(lines[i])
                i += 1
            block = "\n".join(block_lines)
            pb = ProblemBlock(name=name)
            diff = re.search(r"\*\*Difficulty:\*\*\s*(.+?)(?:\n|$)", block)
            if diff:
                pb.difficulty = diff.group(1).strip()
            prob = re.search(r"\*\*Problem:\*\*\s*(.+?)(?=\n\*\*|\n---|\n\n\n|$)", block, re.DOTALL)
            if prob:
                pb.problem = prob.group(1).strip()
            expl = re.search(r"\*\*Explanation:\*\*\s*(.+?)(?=\n\*\*|\n---|\n\n\n|$)", block, re.DOTALL)
            if expl:
                pb.explanation = expl.group(1).strip()
            const = re.search(r"\*\*Constraints:\*\*\s*(.+?)(?=\n\*\*|\n---|\n\n\n|$)", block, re.DOTALL)
            if const:
                pb.constraints = const.group(1).strip()
            time_m = re.search(r"\*\*Time:\*\*\s*(.+?)(?=\n\*\*|\n---|\n\n\n|$)", block, re.DOTALL)
            if time_m:
                pb.time_complexity = time_m.group(1).strip()
            space_m = re.search(r"\*\*Space:\*\*\s*(.+?)(?=\n\*\*|\n---|\n\n\n|$)", block, re.DOTALL)
            if space_m:
                pb.space_complexity = space_m.group(1).strip()
            input_blocks = re.findall(r"\*\*Input(?:\s+\d+)?:\*\*\s*```\s*\n(.*?)```", block, re.DOTALL)
            output_blocks = re.findall(r"\*\*Output(?:\s+\d+)?:\*\*\s*```\s*\n(.*?)```", block, re.DOTALL)
            for inp, out in zip(input_blocks, output_blocks):
                pb.examples.append((inp.strip(), out.strip()))
            if current_pattern not in result:
                result[current_pattern] = []
            result[current_pattern].append(pb)
            continue
        i += 1
    return result


def _parse_assignments(text: str) -> dict[str, str]:
    """Parse 'k1=v1, k2=v2' or 'k1 = v1, k2 = v2' into dict."""
    result: dict[str, str] = {}
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        for part in re.split(r",(?=\s*\w+\s*=)", line):
            part = part.strip()
            if "=" in part:
                k, v = part.split("=", 1)
                result[k.strip()] = v.strip()
    return result


def parse_input_output(inp: str, out: str) -> tuple[dict[str, str], str, dict[str, str] | None] | None:
    """
    Parse input/output blocks into variable assignments and expected output.
    Returns (input_vars, expected_output_str, output_vars_or_none) or None if unparseable.
    output_vars is set when output has assignments like "k = 4, nums = [1,2,3,4,_,_]"
    """
    input_vars = _parse_assignments(inp)
    out_clean = out.strip()
    output_vars = _parse_assignments(out) if "=" in out_clean else None
    return (input_vars, out_clean, output_vars) if input_vars or out_clean else None


def slug_to_fn_name(slug: str) -> str:
    """Convert slug to function name (snake_case)."""
    return slug


def _edge_cases_to_examples(slug: str) -> list[tuple[str, str]]:
    """Convert test cases to (inp_str, out_str) format for parse_input_output.
    Uses test_cases.json if available; falls back to EDGE_CASES for migration."""
    json_cases = TEST_CASES.get(slug, [])
    if json_cases:
        return [
            (", ".join(f"{k} = {v}" for k, v in c.get("input", {}).items()), c.get("expected", ""))
            for c in json_cases
            if c.get("input")
        ]
    # Fallback to legacy EDGE_CASES
    cases = EDGE_CASES.get(slug, [])
    return [
        (", ".join(f"{k} = {v}" for k, v in d.items()), exp)
        for d, exp in cases
    ]


def gen_python_tests(slug: str, examples: list[tuple[str, str]], in_place: bool = False, return_and_modify: bool = False) -> str:
    """Generate Python test block from examples. Quick mode: first 2 samples. Full mode: all samples + edge cases."""
    lines = [
        'if __name__ == "__main__":',
        '    import sys',
        '    quick = "--full" not in sys.argv',
        "    passed = 0",
        "    tests_run = 0",
    ]
    fn = slug_to_fn_name(slug)
    sample_tests = examples[:3]
    edge_tests = _edge_cases_to_examples(slug)
    all_tests = list(sample_tests) + list(edge_tests)
    num_samples = len(sample_tests)
    quick_limit = min(2, num_samples)  # quick mode: first 1-2 samples only
    sort_result = slug in ("three_sum", "four_sum")

    for i, (inp, out) in enumerate(all_tests, 1):
        parsed = parse_input_output(inp, out)
        if not parsed:
            continue
        input_vars, expected, output_vars = parsed
        lines.append(f"    if quick and {i} > {quick_limit}:")
        lines.append(f"        pass  # skip in quick mode")
        lines.append(f"    else:")
        prefix = "        "  # 8 spaces for else block
        lines.append(f"{prefix}tests_run += 1")
        var_lines = []
        for k, v in input_vars.items():
            try:
                val = ast.literal_eval(v)
                var_lines.append(f"{prefix}{k} = {repr(val)}")
            except (ValueError, SyntaxError):
                var_lines.append(f"{prefix}{k} = {v}")
        call_args = ", ".join(input_vars.keys())
        try:
            exp_val = ast.literal_eval(expected)
            exp_repr = repr(exp_val)
        except (ValueError, SyntaxError):
            exp_val = None
            if expected.lower() in ("true", "false"):
                exp_val = expected.lower() == "true"
                exp_repr = repr(exp_val)
            else:
                exp_repr = repr(expected)
        if return_and_modify and output_vars and "k" in output_vars and "nums" in output_vars:
            try:
                k_val = ast.literal_eval(output_vars["k"])
                nums_exp = ast.literal_eval(output_vars["nums"].replace("_", "0"))[:k_val]
            except (ValueError, SyntaxError):
                k_val = 0
                nums_exp = []
            lines.extend(var_lines)
            lines.append(f"{prefix}result = {fn}({call_args})")
            lines.append(f"{prefix}try:")
            lines.append(f"{prefix}    assert result == {k_val}, f'Test {i}: expected k={{result}}'")
            lines.append(f"{prefix}    assert nums[:result] == {repr(nums_exp)}, f'Test {i}: got nums[:{{result}}]={{nums[:result]}}'")
        elif in_place and "nums" in input_vars:
            lines.extend(var_lines)
            lines.append(f"{prefix}{fn}({call_args})")
            lines.append(f"{prefix}try:")
            lines.append(f"{prefix}    assert nums == {exp_repr}, f'Test {i}: got {{nums}}'")
        elif sort_result and isinstance(exp_val, list):
            lines.extend(var_lines)
            lines.append(f"{prefix}result = {fn}({call_args})")
            lines.append(f"{prefix}try:")
            lines.append(f"{prefix}    got = sorted([sorted(x) for x in result])")
            lines.append(f"{prefix}    exp = sorted([sorted(x) for x in {exp_repr}])")
            lines.append(f"{prefix}    assert got == exp, f'Test {{i}}: got {{got}}'")
        elif isinstance(exp_val, float):
            lines.extend(var_lines)
            lines.append(f"{prefix}result = {fn}({call_args})")
            lines.append(f"{prefix}try:")
            lines.append(f"{prefix}    assert abs(result - {exp_repr}) < 1e-5, f'Test {{i}}: got {{result}}'")
        else:
            lines.extend(var_lines)
            lines.append(f"{prefix}result = {fn}({call_args})")
            lines.append(f"{prefix}try:")
            lines.append(f"{prefix}    assert result == {exp_repr}, f'Test {i}: got {{result}}'")
        lines.append(f"{prefix}    passed += 1")
        lines.append(f"{prefix}except AssertionError as e:")
        lines.append(f"{prefix}    print(f'FAIL {{e}}')")
        lines.append(f"{prefix}    exit(1)")
    lines.append(f'    print(f"PASS ({{passed}}/{{tests_run}} tests)")')
    return "\n".join(lines)


def gen_rust_tests(slug: str, examples: list[tuple[str, str]], in_place: bool = False, return_and_modify: bool = False) -> str:
    """Generate Rust test block from examples + edge cases. Rust runs all tests for both quick and full."""
    fn = slug_to_fn_name(slug)
    lines = [
        "#[cfg(test)]",
        "mod tests {",
        "    use super::*;",
    ]
    all_tests = list(examples[:3]) + _edge_cases_to_examples(slug)
    sort_result = slug in ("three_sum", "four_sum")

    for i, (inp, out) in enumerate(all_tests, 1):
        parsed = parse_input_output(inp, out)
        if not parsed:
            continue
        input_vars, expected, output_vars = parsed
        rust_vars = []
        for k, v in input_vars.items():
            try:
                val = ast.literal_eval(v)
                needs_mut = (in_place or return_and_modify) and k in ("nums", "nums1", "height", "heights", "arr")
                if isinstance(val, list):
                    rust_vars.append(f"        let {'mut ' if needs_mut else ''}{k} = vec!{val};")
                else:
                    rust_vars.append(f"        let {k} = {v};")
            except (ValueError, SyntaxError):
                rust_vars.append(f"        let {k} = {v};")
        call_args = ", ".join(
            f"&mut {x}" if (in_place or return_and_modify) and x in ("nums", "nums1", "numbers", "height", "heights", "arr") else x
            for x in input_vars.keys()
        )
        try:
            exp_val = ast.literal_eval(expected)
            if isinstance(exp_val, str):
                exp_rust = repr(exp_val).replace("'", '"')
            elif isinstance(exp_val, list) and exp_val and isinstance(exp_val[0], list):
                exp_rust = "vec!" + str(exp_val).replace("[", "vec![").replace("]", "]")
            elif isinstance(exp_val, list):
                exp_rust = f"vec!{exp_val}"
            else:
                exp_rust = str(exp_val)
        except (ValueError, SyntaxError):
            exp_val = None
            exp_rust = expected.lower() == "true" and "true" or (expected.lower() == "false" and "false" or repr(expected))
        test_name = f"test_{i}" if i <= 3 else f"test_edge_{i - 3}"
        lines.append(f"    #[test]")
        lines.append(f"    fn {test_name}() {{")
        lines.extend(rust_vars)
        if return_and_modify and output_vars and "k" in output_vars and "nums" in output_vars:
            try:
                k_val = ast.literal_eval(output_vars["k"])
                nums_exp = ast.literal_eval(output_vars["nums"].replace("_", "0"))[:k_val]
            except (ValueError, SyntaxError):
                k_val = 0
                nums_exp = []
            lines.append(f"        let result = {fn}({call_args});")
            lines.append(f"        assert_eq!(result, {k_val});")
            lines.append(f"        assert_eq!(&nums[..result], vec!{nums_exp}.as_slice());")
        elif in_place:
            lines.append(f"        {fn}({call_args});")
            lines.append(f"        assert_eq!(nums, {exp_rust});")
        elif sort_result and exp_val is not None and isinstance(exp_val, list) and exp_val and isinstance(exp_val[0], list):
            lines.append(f"        let mut result = {fn}({call_args});")
            lines.append(f"        for v in &mut result {{ v.sort(); }}")
            lines.append(f"        result.sort();")
            lines.append(f"        let mut exp: Vec<Vec<i32>> = {exp_rust};")
            lines.append(f"        for v in &mut exp {{ v.sort(); }}")
            lines.append(f"        exp.sort();")
            lines.append(f"        assert_eq!(result, exp);")
        else:
            lines.append(f"        let result = {fn}({call_args});")
            lines.append(f"        assert_eq!(result, {exp_rust});")
        lines.append(f"    }}")
    lines.append("}")
    return "\n".join(lines)


# Problems that modify input in-place and return nothing (for test generation)
IN_PLACE_SLUGS = {"move_zeroes", "sort_colors"}

# Problems that return a value AND modify input (e.g. remove_duplicates returns k, modifies nums)
RETURN_AND_MODIFY_SLUGS = {"remove_duplicates_sorted"}


def gen_python_file(slug: str, pb: ProblemBlock) -> str:
    """Generate full Python problem file with header and tests."""
    header_lines = [
        f'"""',
        pb.name,
        f"Difficulty: {pb.difficulty}" if pb.difficulty else "",
        "",
        f"Problem: {pb.problem}" if pb.problem else "",
        "",
    ]
    for i, (inp, out) in enumerate(pb.examples[:2], 1):
        header_lines.append(f"Example {i}:")
        header_lines.append(f"  Input:  {inp.replace(chr(10), ' ')[:80]}...")
        header_lines.append(f"  Output: {out.replace(chr(10), ' ')[:80]}")
        header_lines.append("")
    if pb.constraints:
        header_lines.append(f"Constraints: {pb.constraints}")
        header_lines.append("")
    time_str = pb.time_complexity or (SLUG_TO_COMPLEXITY.get(slug, ("", ""))[0])
    space_str = pb.space_complexity or (SLUG_TO_COMPLEXITY.get(slug, ("", ""))[1])
    if time_str or space_str:
        parts = []
        if time_str:
            parts.append(f"Time: {time_str}")
        if space_str:
            parts.append(f"Space: {space_str}")
        header_lines.append(", ".join(parts))
        header_lines.append("")
    if pb.explanation:
        header_lines.append(f"Explanation: {pb.explanation}")
        header_lines.append("")
    header_lines.append('"""')
    header_lines.append("")

    fn = slug_to_fn_name(slug)
    in_place = slug in IN_PLACE_SLUGS
    return_and_modify = slug in RETURN_AND_MODIFY_SLUGS
    sig = "def " + fn
    if "numbers" in str(pb.examples) and "target" in str(pb.examples):
        sig += "(numbers: list[int], target: int)"
    elif "nums" in str(pb.examples).lower() and "target" in str(pb.examples).lower():
        sig += "(nums: list[int], target: int)"
    elif "nums" in str(pb.examples).lower():
        sig += "(nums: list[int])"
    elif "s" in str(pb.examples).lower() and "t" in str(pb.examples).lower():
        sig += "(s: str, t: str)"
    elif "height" in str(pb.examples).lower() or "heights" in str(pb.examples).lower():
        sig += "(height: list[int])" if "height =" in str(pb.examples) else "(heights: list[list[int]])"
    else:
        sig += "()"
    if in_place:
        sig += " -> None:"
    elif return_and_modify:
        sig += " -> int:"
    elif "numbers" in str(pb.examples) or ("nums" in str(pb.examples).lower() and "target" in str(pb.examples).lower()):
        sig += " -> list[int]:"
    else:
        sig += " -> Any:  # specify return type"

    body = f'''
{sig}
    pass
'''
    tests = gen_python_tests(slug, pb.examples, in_place, return_and_modify)
    return "\n".join(header_lines) + body + "\n\n" + tests


def gen_rust_file(slug: str, pb: ProblemBlock) -> str:
    """Generate full Rust problem file with header and tests."""
    header_lines = [
        "//! " + pb.name,
        f"//! Difficulty: {pb.difficulty}" if pb.difficulty else "",
        "//!",
        f"//! Problem: {pb.problem}" if pb.problem else "",
        "//!",
    ]
    for i, (inp, out) in enumerate(pb.examples[:2], 1):
        header_lines.append(f"//! Example {i}:")
        header_lines.append(f"//!   Input:  {inp.replace(chr(10), ' ')[:70]}...")
        header_lines.append(f"//!   Output: {out.replace(chr(10), ' ')[:70]}")
        header_lines.append("//!")
    if pb.constraints:
        header_lines.append(f"//! Constraints: {pb.constraints}")
        header_lines.append("//!")
    time_str = pb.time_complexity or (SLUG_TO_COMPLEXITY.get(slug, ("", ""))[0])
    space_str = pb.space_complexity or (SLUG_TO_COMPLEXITY.get(slug, ("", ""))[1])
    if time_str or space_str:
        parts = []
        if time_str:
            parts.append(f"Time: {time_str}")
        if space_str:
            parts.append(f"Space: {space_str}")
        header_lines.append("//! " + ", ".join(parts))
        header_lines.append("//!")
    if pb.explanation:
        header_lines.append(f"//! Explanation: {pb.explanation}")
        header_lines.append("//!")
    header_lines.append("")

    fn = slug_to_fn_name(slug)
    in_place = slug in IN_PLACE_SLUGS
    return_and_modify = slug in RETURN_AND_MODIFY_SLUGS
    sig = "pub fn " + fn
    if ("numbers" in str(pb.examples) and "target" in str(pb.examples)) or ("nums" in str(pb.examples).lower() and "target" in str(pb.examples).lower()):
        sig += "(numbers: Vec<i32>, target: i32) -> Vec<i32>"
    elif "nums" in str(pb.examples).lower():
        sig += "(nums: &mut Vec<i32>)" if in_place else "(nums: &mut Vec<i32>) -> i32" if return_and_modify else "(nums: Vec<i32>) -> i32"
    elif "heights" in str(pb.examples).lower():
        sig += "(heights: Vec<Vec<i32>>) -> i32"
    else:
        sig += "() -> i32"

    body = f'''
{sig} {{
    todo!()
}}
'''
    tests = gen_rust_tests(slug, pb.examples, in_place, return_and_modify)
    return "\n".join(header_lines) + body + "\n\n" + tests


def get_existing_files(lang: str) -> dict[str, set[str]]:
    """Return {pattern_folder: {slug1, slug2, ...}} for existing files."""
    existing: dict[str, set[str]] = {}
    for pf in PATTERNS:
        ext = ".py" if lang == "python" else ".rs"
        folder = BASE / lang / pf
        if not folder.exists():
            existing[pf] = set()
            continue
        slugs = {f.stem for f in folder.glob(f"*{ext}") if f.name != "README.md"}
        existing[pf] = slugs
    return existing


def main():
    parsed = parse_problem_blocks()
    if not parsed:
        # Fallback: use simple name-only parse
        content = QUESTIONS_FILE.read_text(encoding="utf-8")
        parsed = {}
        current = None
        for line in content.splitlines():
            if re.match(r"^## (\d+)\.", line):
                current = int(re.match(r"^## (\d+)\.", line).group(1))
                if current <= 49:
                    parsed[current] = parsed.get(current, [])
            if current and current <= 49:
                q = re.match(r"^### Q\d+ — (.+)$", line)
                if q:
                    parsed[current].append(ProblemBlock(name=q.group(1).strip()))

    py_existing = get_existing_files("python")
    rust_existing = get_existing_files("rust")

    updated = []
    for pattern_num, problem_blocks in parsed.items():
        if pattern_num > len(PATTERNS):
            continue
        pf = PATTERNS[pattern_num - 1]
        for pb in problem_blocks:
            slug = name_to_slug(pb.name)
            py_path = BASE / "python" / pf / f"{slug}.py"
            rs_path = BASE / "rust" / pf / f"{slug}.rs"
            py_path.parent.mkdir(parents=True, exist_ok=True)
            rs_path.parent.mkdir(parents=True, exist_ok=True)
            py_content = gen_python_file(slug, pb)
            rs_content = gen_rust_file(slug, pb)
            py_path.write_text(py_content, encoding="utf-8")
            rs_path.write_text(rs_content, encoding="utf-8")
            updated.append(str(py_path))
            updated.append(str(rs_path))

    for p in sorted(set(updated)):
        print(f"Updated {p}")
    print(f"\nTotal files updated: {len(updated)}")


if __name__ == "__main__":
    main()
