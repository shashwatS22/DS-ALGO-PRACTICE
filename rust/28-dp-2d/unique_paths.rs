//! Unique Paths
//! Difficulty: Medium
//!
//! Problem: A robot starts at top-left of an m×n grid and can only move right or down. How many unique paths to bottom-right?
//!
//! Example 1:
//!   Input:  m = 3, n = 7...
//!   Output: 28
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn unique_paths() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let m = 3;
        let n = 7;
        let result = unique_paths(m, n);
        assert_eq!(result, 28);
    }
    #[test]
    fn test_2() {
        let m = 3;
        let n = 7;
        let result = unique_paths(m, n);
        assert_eq!(result, 28);
    }
}