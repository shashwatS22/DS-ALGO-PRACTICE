//! Set Matrix Zeroes
//! Difficulty: Medium
//!
//! Problem: If an element is 0, set its entire row and column to 0. Do it in-place.
//!
//! Example 1:
//!   Input:  matrix = [[1,1,1],[1,0,1],[1,1,1]]...
//!   Output: [[1,0,1],[0,0,0],[1,0,1]]
//!
//! Time: O(mn), Space: O(1)
//!

pub fn set_matrix_zeroes() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let matrix = vec![[1, 1, 1], [1, 0, 1], [1, 1, 1]];
        let result = set_matrix_zeroes(matrix);
        assert_eq!(result, vec!vec![vec![1, 0, 1], vec![0, 0, 0], vec![1, 0, 1]]);
    }
    #[test]
    fn test_2() {
        let matrix = vec![[1, 1, 1], [1, 0, 1], [1, 1, 1]];
        let result = set_matrix_zeroes(matrix);
        assert_eq!(result, vec!vec![vec![1, 0, 1], vec![0, 0, 0], vec![1, 0, 1]]);
    }
}