//! IPO (Maximize Capital)
//! Difficulty: Hard
//!
//! Problem: You have w initial capital and can do at most k projects. Each project has a profit and required capital. Maximize your total capital.
//!
//! Example 1:
//!   Input:  k = 2 w = 0 profits = [1, 2, 3] capital = [0, 1, 1]...
//!   Output: 4
//!
//! Time: O(n log n), Space: O(n)
//!

pub fn ipo() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let k = 2;
        let w = 0;
        let profits = vec![1, 2, 3];
        let capital = vec![0, 1, 1];
        let result = ipo(k, w, profits, capital);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let k = 2;
        let w = 0;
        let profits = vec![1, 2, 3];
        let capital = vec![0, 1, 1];
        let result = ipo(k, w, profits, capital);
        assert_eq!(result, 4);
    }
}