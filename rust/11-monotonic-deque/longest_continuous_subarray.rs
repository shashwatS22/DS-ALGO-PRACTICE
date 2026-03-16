//! Longest Continuous Subarray With Absolute Diff ≤ Limit
//! Difficulty: Medium
//!
//! Problem: Given an integer array and limit, return the size of the longest subarray where the absolute difference between any two elements is ≤ limit.
//!
//! Example 1:
//!   Input:  nums = [8, 2, 4, 7] limit = 4...
//!   Output: 2
//!
//! Example 2:
//!   Input:  nums = [10, 1, 2, 4, 7, 2] limit = 5...
//!   Output: 4
//!
//! Time: O(n), Space: O(k)
//!

pub fn longest_continuous_subarray(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![8, 2, 4, 7];
        let limit = 4;
        let result = longest_continuous_subarray(nums, limit);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![10, 1, 2, 4, 7, 2];
        let limit = 5;
        let result = longest_continuous_subarray(nums, limit);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_3() {
        let nums = vec![8, 2, 4, 7];
        let limit = 4;
        let result = longest_continuous_subarray(nums, limit);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![10, 1, 2, 4, 7, 2];
        let limit = 5;
        let result = longest_continuous_subarray(nums, limit);
        assert_eq!(result, 4);
    }
}