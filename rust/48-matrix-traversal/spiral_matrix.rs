//! Spiral Matrix
//! Difficulty: Medium
//!
//! Problem: Return all elements of an m×n matrix in spiral order.
//!
//! Example 1:
//!   Input:  matrix = [[1,2,3],[4,5,6],[7,8,9]]...
//!   Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn spiral_matrix() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let matrix = vec![[1, 2, 3], [4, 5, 6], [7, 8, 9]];
        let result = spiral_matrix(matrix);
        assert_eq!(result, vec![1, 2, 3, 6, 9, 8, 7, 4, 5]);
    }
    #[test]
    fn test_2() {
        let matrix = vec![[1, 2, 3], [4, 5, 6], [7, 8, 9]];
        let result = spiral_matrix(matrix);
        assert_eq!(result, vec![1, 2, 3, 6, 9, 8, 7, 4, 5]);
    }
}