//! Surrounded Regions
//! Difficulty: Medium
//!
//! Problem: Given a board of 'X' and 'O', capture all regions of 'O' surrounded by 'X' (4-directional). 'O's on or connected to border are not captured.
//!
//! Example 1:
//!   Input:  board = [   ["X","X","X","X"],   ["X","O","O","X"],   ["X","X","O","X"...
//!   Output: [   ["X","X","X","X"],   ["X","X","X","X"],   ["X","X","X","X"],   ["X
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn surrounded_regions() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let board = [;
        let result = surrounded_regions(board);
        assert_eq!(result, vec!vec![vec!['X', 'X', 'X', 'X'], vec!['X', 'X', 'X', 'X'], vec!['X', 'X', 'X', 'X'], vec!['X', 'O', 'X', 'X']]);
    }
    #[test]
    fn test_2() {
        let board = [;
        let result = surrounded_regions(board);
        assert_eq!(result, vec!vec![vec!['X', 'X', 'X', 'X'], vec!['X', 'X', 'X', 'X'], vec!['X', 'X', 'X', 'X'], vec!['X', 'O', 'X', 'X']]);
    }
}