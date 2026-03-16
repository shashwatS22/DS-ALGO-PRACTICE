//! Minimum Path Sum
//! Difficulty: Medium
//!
//! Problem: Given an m×n grid of non-negative integers, find the path from top-left to bottom-right that minimizes the sum.
//!
//! Example 1:
//!   Input:  grid = [[1,3,1],[1,5,1],[4,2,1]]...
//!   Output: 7
//!
//! Time: O(mn), Space: O(mn)
//!
//! Explanation: Path 1→3→1→1→1.
//!

pub fn minimum_path_sum() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let grid = vec![[1, 3, 1], [1, 5, 1], [4, 2, 1]];
        let result = minimum_path_sum(grid);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_2() {
        let grid = vec![[1, 3, 1], [1, 5, 1], [4, 2, 1]];
        let result = minimum_path_sum(grid);
        assert_eq!(result, 7);
    }
}