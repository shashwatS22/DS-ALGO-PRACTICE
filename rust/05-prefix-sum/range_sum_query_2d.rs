//! 2D Range Sum Query
//! Difficulty: Medium
//!
//! Problem: Given a 2D matrix, handle multiple sumRegion(row1,col1,row2,col2) queries returning the sum of elements in the rectangle from (row1,col1) to (row2,col2).
//!
//! Example 1:
//!   Input:  matrix = [   [3, 0, 1, 4, 2],   [5, 6, 3, 2, 1],   [1, 2, 0, 1, 5],   ...
//!   Output: 8
//!
//! Time: O(mn) build, O(1) query, Space: O(mn)
//!

pub fn range_sum_query_2d() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let matrix = [;
        let query = sumRegion(2,1,4,3);
        let result = range_sum_query_2d(matrix, query);
        assert_eq!(result, 8);
    }
    #[test]
    fn test_2() {
        let matrix = [;
        let query = sumRegion(2,1,4,3);
        let result = range_sum_query_2d(matrix, query);
        assert_eq!(result, 8);
    }
}