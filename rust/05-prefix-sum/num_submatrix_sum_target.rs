//! Number of Submatrices That Sum to Target
//! Difficulty: Hard
//!
//! Problem: Given a matrix and a target, return the number of non-empty submatrices that sum to target.
//!
//! Example 1:
//!   Input:  matrix = [[0,1,0],[1,1,1],[0,1,0]] target = 0...
//!   Output: 4
//!
//! Time: O(m²n), Space: O(mn)
//!

pub fn num_submatrix_sum_target() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let matrix = vec![[0, 1, 0], [1, 1, 1], [0, 1, 0]];
        let target = 0;
        let result = num_submatrix_sum_target(matrix, target);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let matrix = vec![[0, 1, 0], [1, 1, 1], [0, 1, 0]];
        let target = 0;
        let result = num_submatrix_sum_target(matrix, target);
        assert_eq!(result, 4);
    }
}