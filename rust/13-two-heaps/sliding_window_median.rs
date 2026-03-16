//! Sliding Window Median
//! Difficulty: Hard
//!
//! Problem: Given an array and window size k, return the median of each window.
//!
//! Example 1:
//!   Input:  nums = [1, 3, -1, -3, 5, 3, 6, 7] k = 3...
//!   Output: [1.0, -1.0, -1.0, 3.0, 5.0, 6.0]
//!
//! Time: O(n log k), Space: O(k)
//!

pub fn sliding_window_median(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 3, -1, -3, 5, 3, 6, 7];
        let k = 3;
        let result = sliding_window_median(nums, k);
        assert_eq!(result, vec![1.0, -1.0, -1.0, 3.0, 5.0, 6.0]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 3, -1, -3, 5, 3, 6, 7];
        let k = 3;
        let result = sliding_window_median(nums, k);
        assert_eq!(result, vec![1.0, -1.0, -1.0, 3.0, 5.0, 6.0]);
    }
}