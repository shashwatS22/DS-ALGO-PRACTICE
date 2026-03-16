//! Subsets II (with duplicates)
//! Difficulty: Medium
//!
//! Problem: Given an array that may contain duplicates, return all unique subsets.
//!
//! Example 1:
//!   Input:  nums = [1, 2, 2]...
//!   Output: [[], [1], [2], [1,2], [2,2], [1,2,2]]
//!
//! Time: O(n × 2ⁿ), Space: O(n)
//!

pub fn subsets_ii(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 2];
        let result = subsets_ii(nums);
        assert_eq!(result, vec!vec![vec![], vec![1], vec![2], vec![1, 2], vec![2, 2], vec![1, 2, 2]]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 2];
        let result = subsets_ii(nums);
        assert_eq!(result, vec!vec![vec![], vec![1], vec![2], vec![1, 2], vec![2, 2], vec![1, 2, 2]]);
    }
}