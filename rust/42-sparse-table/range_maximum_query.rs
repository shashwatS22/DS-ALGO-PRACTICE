//! Range Maximum Query
//! Difficulty: Medium
//!
//! Problem: Same as Q1 but for maximum.
//!
//! Example 1:
//!   Input:  arr = [1, 3, 2, 7, 9, 11, 3, 5, 8] query = (1, 6)...
//!   Output: 11
//!

pub fn range_maximum_query() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let arr = vec![1, 3, 2, 7, 9, 11, 3, 5, 8];
        let query = (1, 6);
        let result = range_maximum_query(arr, query);
        assert_eq!(result, 11);
    }
    #[test]
    fn test_2() {
        let arr = vec![1, 3, 2, 7, 9, 11, 3, 5, 8];
        let query = (1, 6);
        let result = range_maximum_query(arr, query);
        assert_eq!(result, 11);
    }
}