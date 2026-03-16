//! 132 Pattern
//! Difficulty: Medium
//!
//! Problem: Given an array, return true if there exist indices i < j < k such that nums[i] < nums[k] < nums[j].
//!
//! Example 1:
//!   Input:  nums = [3, 1, 4, 2]...
//!   Output: true
//!
//! Example 2:
//!   Input:  nums = [-1, 3, 2, 0]...
//!   Output: true
//!
//! Time: O(n), Space: O(n)
//!

pub fn pattern_132(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![3, 1, 4, 2];
        let result = pattern_132(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let nums = vec![-1, 3, 2, 0];
        let result = pattern_132(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_3() {
        let nums = vec![3, 1, 4, 2];
        let result = pattern_132(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![-1, 3, 2, 0];
        let result = pattern_132(nums);
        assert_eq!(result, true);
    }
}