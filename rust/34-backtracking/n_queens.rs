//! N-Queens
//! Difficulty: Hard
//!
//! Problem: Place n queens on an n×n chessboard so no two attack each other. Return all distinct solutions.
//!
//! Example 1:
//!   Input:  n = 4...
//!   Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
//!
//! Time: O(n!), Space: O(n)
//!

pub fn n_queens() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let result = n_queens(n);
        assert_eq!(result, vec!vec![vec!['.Q..', '...Q', 'Q...', '..Q.'], vec!['..Q.', 'Q...', '...Q', '.Q..']]);
    }
    #[test]
    fn test_2() {
        let n = 4;
        let result = n_queens(n);
        assert_eq!(result, vec!vec![vec!['.Q..', '...Q', 'Q...', '..Q.'], vec!['..Q.', 'Q...', '...Q', '.Q..']]);
    }
}