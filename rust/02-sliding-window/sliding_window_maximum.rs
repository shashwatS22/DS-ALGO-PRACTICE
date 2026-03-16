//! Sliding Window Maximum
//! Difficulty: Hard
//!
//! Problem: Given an integer array and window size k, return the maximum in each sliding window of size k.
//!
//! Example 1:
//!   Input:  nums = [1, 3, -1, -3, 5, 3, 6, 7] k = 3...
//!   Output: [3, 3, 5, 5, 6, 7]
//!
//! Time: O(n), Space: O(k)
//!

pub fn sliding_window_maximum(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 3, -1, -3, 5, 3, 6, 7];
        let k = 3;
        let result = sliding_window_maximum(nums, k);
        assert_eq!(result, vec![3, 3, 5, 5, 6, 7]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2];
        let k = 2;
        let result = sliding_window_maximum(nums, k);
        assert_eq!(result, vec![2]);
    }
    #[test]
    fn test_3() {
        let nums = vec![1, 2, 3];
        let k = 3;
        let result = sliding_window_maximum(nums, k);
        assert_eq!(result, vec![3]);
    }
}