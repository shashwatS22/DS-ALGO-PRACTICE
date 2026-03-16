//! Rotting Oranges
//! Difficulty: Medium
//!
//! Problem: In a grid, 0=empty, 1=fresh, 2=rotten. Every minute, rotten oranges make adjacent fresh ones rotten. Return minutes until no fresh oranges remain, or -1 if impossible.
//!
//! Example 1:
//!   Input:  grid = [[2,1,1],[1,1,0],[0,1,1]]...
//!   Output: 4
//!
//! Example 2:
//!   Input:  grid = [[2,1,1],[0,1,1],[1,0,1]]...
//!   Output: -1
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn rotting_oranges() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let grid = vec![[2, 1, 1], [1, 1, 0], [0, 1, 1]];
        let result = rotting_oranges(grid);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let grid = vec![[2, 1, 1], [0, 1, 1], [1, 0, 1]];
        let result = rotting_oranges(grid);
        assert_eq!(result, -1);
    }
    #[test]
    fn test_3() {
        let grid = vec![[2, 1, 1], [1, 1, 0], [0, 1, 1]];
        let result = rotting_oranges(grid);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_edge_1() {
        let grid = vec![[2, 1, 1], [0, 1, 1], [1, 0, 1]];
        let result = rotting_oranges(grid);
        assert_eq!(result, -1);
    }
}