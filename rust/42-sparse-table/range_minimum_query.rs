//! Range Minimum Query
//! Difficulty: Medium
//!
//! Problem: Given an array and multiple queries of the form (l, r), answer each in O(1) after O(n log n) preprocessing. Return the minimum in arr[l..r].
//!
//! Example 1:
//!   Input:  arr = [2, 4, 3, 1, 6, 7, 8, 9, 1, 7] queries = [(0,4),(4,7),(2,9)]...
//!   Output: [1, 6, 1]
//!

pub fn range_minimum_query() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let arr = vec![2, 4, 3, 1, 6, 7, 8, 9, 1, 7];
        let queries = vec![(0, 4), (4, 7), (2, 9)];
        let result = range_minimum_query(arr, queries);
        assert_eq!(result, vec![1, 6, 1]);
    }
    #[test]
    fn test_2() {
        let arr = vec![2, 4, 3, 1, 6, 7, 8, 9, 1, 7];
        let queries = vec![(0, 4), (4, 7), (2, 9)];
        let result = range_minimum_query(arr, queries);
        assert_eq!(result, vec![1, 6, 1]);
    }
}