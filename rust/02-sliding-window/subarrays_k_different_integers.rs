//! Subarrays with K Different Integers
//! Difficulty: Hard
//!
//! Problem: Given an integer array and k, return the number of good subarrays. A good subarray has exactly k different integers.
//!
//! Example 1:
//!   Input:  nums = [1, 2, 1, 2, 3] k = 2...
//!   Output: 7
//!
//! Time: O(n), Space: O(k)
//!

pub fn subarrays_k_different_integers(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 1, 2, 3];
        let k = 2;
        let result = subarrays_k_different_integers(nums, k);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 1, 2, 3];
        let k = 2;
        let result = subarrays_k_different_integers(nums, k);
        assert_eq!(result, 7);
    }
}