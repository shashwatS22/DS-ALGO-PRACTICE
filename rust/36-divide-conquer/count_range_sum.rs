//! Count of Range Sum
//! Difficulty: Hard
//!
//! Problem: Given an array and range [lower, upper], count the number of range sums that lie in [lower, upper]. Use D&C over prefix sums.
//!
//! Example 1:
//!   Input:  nums = [-2, 5, -1] lower = -2, upper = 2...
//!   Output: 3
//!

pub fn count_range_sum(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-2, 5, -1];
        let lower = -2;
        let upper = 2;
        let result = count_range_sum(nums, lower, upper);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let nums = vec![-2, 5, -1];
        let lower = -2;
        let upper = 2;
        let result = count_range_sum(nums, lower, upper);
        assert_eq!(result, 3);
    }
}