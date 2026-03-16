//! 3Sum
//! Difficulty: Medium
//!
//! Problem: Given an integer array, return all unique triplets that sum to zero.
//!
//! Example 1:
//!   Input:  nums = [-1, 0, 1, 2, -1, -4]...
//!   Output: [[-1, -1, 2], [-1, 0, 1]]
//!
//! Time: O(n²), Space: O(1)
//!

pub fn three_sum(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-1, 0, 1, 2, -1, -4];
        let mut result = three_sum(nums);
        for v in &mut result { v.sort(); }
        result.sort();
        let mut exp: Vec<Vec<i32>> = vec!vec![vec![-1, -1, 2], vec![-1, 0, 1]];
        for v in &mut exp { v.sort(); }
        exp.sort();
        assert_eq!(result, exp);
    }
    #[test]
    fn test_2() {
        let nums = vec![];
        let result = three_sum(nums);
        assert_eq!(result, vec![]);
    }
    #[test]
    fn test_3() {
        let nums = vec![0, 0, 0];
        let mut result = three_sum(nums);
        for v in &mut result { v.sort(); }
        result.sort();
        let mut exp: Vec<Vec<i32>> = vec!vec![vec![0, 0, 0]];
        for v in &mut exp { v.sort(); }
        exp.sort();
        assert_eq!(result, exp);
    }
}