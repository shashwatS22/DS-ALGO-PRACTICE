//! Top K Frequent Elements
//! Difficulty: Medium
//!
//! Problem: Given an integer array and k, return the k most frequent elements.
//!
//! Example 1:
//!   Input:  nums = [1, 1, 1, 2, 2, 3] k = 2...
//!   Output: [1, 2]
//!
//! Time: O(n log k), Space: O(n)
//!

pub fn top_k_frequent(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 1, 1, 2, 2, 3];
        let k = 2;
        let result = top_k_frequent(nums, k);
        assert_eq!(result, vec![1, 2]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 1, 1, 2, 2, 3];
        let k = 2;
        let result = top_k_frequent(nums, k);
        assert_eq!(result, vec![1, 2]);
    }
}