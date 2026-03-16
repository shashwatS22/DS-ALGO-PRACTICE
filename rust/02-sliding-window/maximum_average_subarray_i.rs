//! Maximum Average Subarray I
//! Difficulty: Easy
//!
//! Problem: Given an integer array and k, find a contiguous subarray of length k with the maximum average value.
//!
//! Example 1:
//!   Input:  nums = [1, 12, -5, -6, 50, 3] k = 4...
//!   Output: 12.75
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: [12, -5, -6, 50] has average (12-5-6+50)/4 = 12.75.
//!

pub fn maximum_average_subarray_i(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 12, -5, -6, 50, 3];
        let k = 4;
        let result = maximum_average_subarray_i(nums, k);
        assert_eq!(result, 12.75);
    }
    #[test]
    fn test_2() {
        let nums = vec![1];
        let k = 1;
        let result = maximum_average_subarray_i(nums, k);
        assert_eq!(result, 1.0);
    }
    #[test]
    fn test_3() {
        let nums = vec![1, 2, 3];
        let k = 3;
        let result = maximum_average_subarray_i(nums, k);
        assert_eq!(result, 2.0);
    }
}