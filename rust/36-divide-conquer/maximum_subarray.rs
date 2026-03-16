//! Maximum Subarray (D&C approach)
//! Difficulty: Medium
//!
//! Problem: Find the contiguous subarray with the largest sum (solve using divide and conquer).
//!
//! Example 1:
//!   Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]...
//!   Output: 6
//!
//! Explanation: [4,-1,2,1] has sum 6.
//!

pub fn maximum_subarray(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-2, 1, -3, 4, -1, 2, 1, -5, 4];
        let result = maximum_subarray(nums);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_2() {
        let nums = vec![-2, 1, -3, 4, -1, 2, 1, -5, 4];
        let result = maximum_subarray(nums);
        assert_eq!(result, 6);
    }
}