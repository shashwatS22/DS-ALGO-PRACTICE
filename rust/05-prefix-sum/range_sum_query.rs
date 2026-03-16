//! Range Sum Query
//! Difficulty: Easy
//!
//! Problem: Given an integer array, handle multiple sumRange(left, right) queries returning the sum of elements between left and right indices inclusive.
//!
//! Example 1:
//!   Input:  nums = [-2, 0, 3, -5, 2, -1] queries = [sumRange(0,2), sumRange(2,5), ...
//!   Output: [1, -1, -3]
//!
//! Time: O(n) build, O(1) query, Space: O(n)
//!

pub fn range_sum_query(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-2, 0, 3, -5, 2, -1];
        let queries = [sumRange(0,2), sumRange(2,5), sumRange(0,5)];
        let result = range_sum_query(nums, queries);
        assert_eq!(result, vec![1, -1, -3]);
    }
    #[test]
    fn test_2() {
        let nums = vec![-2, 0, 3, -5, 2, -1];
        let queries = [sumRange(0,2), sumRange(2,5), sumRange(0,5)];
        let result = range_sum_query(nums, queries);
        assert_eq!(result, vec![1, -1, -3]);
    }
}