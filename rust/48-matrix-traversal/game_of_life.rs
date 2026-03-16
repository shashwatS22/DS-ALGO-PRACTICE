//! Game of Life
//! Difficulty: Medium
//!
//! Problem: Apply one step of Conway's Game of Life: cells live/die based on their 8-neighbor count. Update in-place.
//!
//! Example 1:
//!   Input:  board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]...
//!   Output: [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
//!

pub fn game_of_life() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let board = vec![[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]];
        let result = game_of_life(board);
        assert_eq!(result, vec!vec![vec![0, 0, 0], vec![1, 0, 1], vec![0, 1, 1], vec![0, 1, 0]]);
    }
    #[test]
    fn test_2() {
        let board = vec![[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]];
        let result = game_of_life(board);
        assert_eq!(result, vec!vec![vec![0, 0, 0], vec![1, 0, 1], vec![0, 1, 1], vec![0, 1, 0]]);
    }
}