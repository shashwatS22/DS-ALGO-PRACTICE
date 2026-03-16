//! Subarray Sum Equals K
//! Difficulty: Medium
//!
//! Problem: Given an integer array and k, return the total number of subarrays whose sum equals k.
//!
//! Example 1:
//!   Input:  nums = [1, 1, 1] k = 2...
//!   Output: 2
//!
//! Example 2:
//!   Input:  nums = [1, 2, 3] k = 3...
//!   Output: 2
//!
//! Time: O(n), Space: O(n)
//!

pub fn subarray_sum_equals_k(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 1, 1];
        let k = 2;
        let result = subarray_sum_equals_k(nums, k);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 3];
        let k = 3;
        let result = subarray_sum_equals_k(nums, k);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_3() {
        let nums = vec![1, 1, 1];
        let k = 2;
        let result = subarray_sum_equals_k(nums, k);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![1, 2, 3];
        let k = 3;
        let result = subarray_sum_equals_k(nums, k);
        assert_eq!(result, 2);
    }
}