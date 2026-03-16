//! Shortest Path in Binary Matrix
//! Difficulty: Medium
//!
//! Problem: In an n×n binary matrix, find the length of the shortest clear path (only 0s) from top-left to bottom-right. Return -1 if no such path. 8-directional movement.
//!
//! Example 1:
//!   Input:  grid = [[0,1],[1,0]]...
//!   Output: 2
//!
//! Example 2:
//!   Input:  grid = [[0,0,0],[1,1,0],[1,1,0]]...
//!   Output: 4
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn shortest_path_binary_matrix() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let grid = vec![[0, 1], [1, 0]];
        let result = shortest_path_binary_matrix(grid);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let grid = vec![[0, 0, 0], [1, 1, 0], [1, 1, 0]];
        let result = shortest_path_binary_matrix(grid);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_3() {
        let grid = vec![[0, 1], [1, 0]];
        let result = shortest_path_binary_matrix(grid);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_1() {
        let grid = vec![[0, 0, 0], [1, 1, 0], [1, 1, 0]];
        let result = shortest_path_binary_matrix(grid);
        assert_eq!(result, 4);
    }
}