//! Falling Squares
//! Difficulty: Hard
//!
//! Problem: Squares fall onto an infinite X-axis. After each drop, return the height of the tallest stack.
//!
//! Example 1:
//!   Input:  positions = [[1,2],[2,3],[6,1]]...
//!   Output: [2, 5, 5]
//!

pub fn falling_squares() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let positions = vec![[1, 2], [2, 3], [6, 1]];
        let result = falling_squares(positions);
        assert_eq!(result, vec![2, 5, 5]);
    }
    #[test]
    fn test_2() {
        let positions = vec![[1, 2], [2, 3], [6, 1]];
        let result = falling_squares(positions);
        assert_eq!(result, vec![2, 5, 5]);
    }
}