//! Range Sum Query Mutable
//! Difficulty: Medium
//!

//!
//! Example 1:
//!   Input:  nums = [1, 3, 5] queries: sumRange(0,2) → update(1,2) → sumRange(0,2)...
//!   Output: 9, null, 8
//!

pub fn range_sum_query_mutable(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 3, 5];
        let result = range_sum_query_mutable(nums);
        assert_eq!(result, '9, null, 8');
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 3, 5];
        let result = range_sum_query_mutable(nums);
        assert_eq!(result, '9, null, 8');
    }
}