//! Range Sum Query Mutable
//! Difficulty: Medium
//!
//! Problem: Design a data structure that handles point updates and range sum queries on a mutable array.
//!
//! Example 1:
//!   Input:  ["NumArray","sumRange","update","sumRange"] [[[1,3,5]],[0,2],[1,2],[0,...
//!   Output: [null, 9, null, 8]
//!

pub fn range_sum_query_mutable() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = range_sum_query_mutable();
        assert_eq!(result, '[null, 9, null, 8]');
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 3, 5];
        let result = range_sum_query_mutable(nums);
        assert_eq!(result, '9, null, 8');
    }
}