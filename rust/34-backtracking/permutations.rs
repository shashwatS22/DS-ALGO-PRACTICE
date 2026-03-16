//! Permutations
//! Difficulty: Medium
//!
//! Problem: Given an array of distinct integers, return all possible permutations.
//!
//! Example 1:
//!   Input:  nums = [1, 2, 3]...
//!   Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
//!
//! Time: O(n × n!), Space: O(n)
//!

pub fn permutations(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 3];
        let result = permutations(nums);
        assert_eq!(result, vec!vec![vec![1, 2, 3], vec![1, 3, 2], vec![2, 1, 3], vec![2, 3, 1], vec![3, 1, 2], vec![3, 2, 1]]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 3];
        let result = permutations(nums);
        assert_eq!(result, vec!vec![vec![1, 2, 3], vec![1, 3, 2], vec![2, 1, 3], vec![2, 3, 1], vec![3, 1, 2], vec![3, 2, 1]]);
    }
}