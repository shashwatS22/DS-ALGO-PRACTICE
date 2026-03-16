//! Kth Largest Element in Array
//! Difficulty: Medium
//!
//! Problem: Given an integer array and k, return the kth largest element (not kth distinct).
//!
//! Example 1:
//!   Input:  nums = [3, 2, 1, 5, 6, 4] k = 2...
//!   Output: 5
//!
//! Time: O(n log k), Space: O(k)
//!

pub fn kth_largest(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![3, 2, 1, 5, 6, 4];
        let k = 2;
        let result = kth_largest(nums, k);
        assert_eq!(result, 5);
    }
    #[test]
    fn test_2() {
        let nums = vec![3, 2, 1, 5, 6, 4];
        let k = 2;
        let result = kth_largest(nums, k);
        assert_eq!(result, 5);
    }
}