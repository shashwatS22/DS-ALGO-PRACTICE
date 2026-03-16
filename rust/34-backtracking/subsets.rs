//! Subsets
//! Difficulty: Medium
//!
//! Problem: Given an integer array of unique elements, return all possible subsets (power set).
//!
//! Example 1:
//!   Input:  nums = [1, 2, 3]...
//!   Output: [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]
//!
//! Time: O(n × 2ⁿ), Space: O(n)
//!

pub fn subsets(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 3];
        let result = subsets(nums);
        assert_eq!(result, vec!vec![vec![], vec![1], vec![2], vec![3], vec![1, 2], vec![1, 3], vec![2, 3], vec![1, 2, 3]]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 3];
        let result = subsets(nums);
        assert_eq!(result, vec!vec![vec![], vec![1], vec![2], vec![3], vec![1, 2], vec![1, 3], vec![2, 3], vec![1, 2, 3]]);
    }
}