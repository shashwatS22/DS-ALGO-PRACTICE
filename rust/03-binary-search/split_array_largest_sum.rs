//! Split Array Largest Sum
//! Difficulty: Hard
//!
//! Problem: Given an integer array and m, split the array into m non-empty contiguous subarrays. Minimize the largest sum among the m subarrays.
//!
//! Example 1:
//!   Input:  nums = [7, 2, 5, 10, 8] m = 2...
//!   Output: 18
//!
//! Time: O(n log range), Space: O(1)
//!
//! Explanation: Split into [7,2,5] and [10,8]. Largest sum = max(14, 18) = 18.
//!

pub fn split_array_largest_sum(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![7, 2, 5, 10, 8];
        let m = 2;
        let result = split_array_largest_sum(nums, m);
        assert_eq!(result, 18);
    }
    #[test]
    fn test_2() {
        let nums = vec![1];
        let m = 1;
        let result = split_array_largest_sum(nums, m);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let nums = vec![1, 2];
        let m = 2;
        let result = split_array_largest_sum(nums, m);
        assert_eq!(result, 2);
    }
}