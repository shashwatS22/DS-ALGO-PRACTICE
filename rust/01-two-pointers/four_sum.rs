//! 4Sum
//! Difficulty: Hard
//!
//! Problem: Given an integer array and a target, return all unique quadruplets that sum to target.
//!
//! Example 1:
//!   Input:  nums = [1, 0, -1, 0, -2, 2] target = 0...
//!   Output: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
//!
//! Time: O(n³), Space: O(1)
//!

pub fn four_sum(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 0, -1, 0, -2, 2];
        let target = 0;
        let mut result = four_sum(nums, target);
        for v in &mut result { v.sort(); }
        result.sort();
        let mut exp: Vec<Vec<i32>> = vec!vec![vec![-2, -1, 1, 2], vec![-2, 0, 0, 2], vec![-1, 0, 0, 1]];
        for v in &mut exp { v.sort(); }
        exp.sort();
        assert_eq!(result, exp);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 0, -1, 0];
        let target = 0;
        let mut result = four_sum(nums, target);
        for v in &mut result { v.sort(); }
        result.sort();
        let mut exp: Vec<Vec<i32>> = vec!vec![vec![-1, 0, 0, 1]];
        for v in &mut exp { v.sort(); }
        exp.sort();
        assert_eq!(result, exp);
    }
}