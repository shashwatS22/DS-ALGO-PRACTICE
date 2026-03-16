//! Subarray Sums Divisible by K
//! Difficulty: Medium
//!
//! Problem: Given an integer array and k, return the number of non-empty subarrays with a sum divisible by k.
//!
//! Example 1:
//!   Input:  nums = [4, 5, 0, -2, -3, 1] k = 5...
//!   Output: 7
//!
//! Time: O(n), Space: O(k)
//!

pub fn subarray_sums_divisible_by_k(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![4, 5, 0, -2, -3, 1];
        let k = 5;
        let result = subarray_sums_divisible_by_k(nums, k);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_2() {
        let nums = vec![4, 5, 0, -2, -3, 1];
        let k = 5;
        let result = subarray_sums_divisible_by_k(nums, k);
        assert_eq!(result, 7);
    }
}