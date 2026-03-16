//! Combination Sum
//! Difficulty: Medium
//!
//! Problem: Given distinct candidates and a target, return all unique combinations that sum to target. Same number may be used multiple times.
//!
//! Example 1:
//!   Input:  candidates = [2, 3, 6, 7] target = 7...
//!   Output: [[2,2,3],[7]]
//!
//! Time: O(n^(t/m)), Space: O(t/m)
//!

pub fn combination_sum() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let candidates = vec![2, 3, 6, 7];
        let target = 7;
        let result = combination_sum(candidates, target);
        assert_eq!(result, vec!vec![vec![2, 2, 3], vec![7]]);
    }
    #[test]
    fn test_2() {
        let candidates = vec![2, 3, 6, 7];
        let target = 7;
        let result = combination_sum(candidates, target);
        assert_eq!(result, vec!vec![vec![2, 2, 3], vec![7]]);
    }
}