//! Binary Tree Maximum Path Sum
//! Difficulty: Hard
//!
//! Problem: A path in a binary tree is any sequence of nodes with no repeated nodes. The path sum is the sum of node values. Return the maximum path sum.
//!
//! Example 1:
//!   Input:  root = [-10, 9, 20, null, null, 15, 7]...
//!   Output: 42
//!
//! Explanation: Path: 15→20→7, sum = 42.
//!

pub fn binary_tree_max_path_sum() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [-10, 9, 20, null, null, 15, 7];
        let result = binary_tree_max_path_sum(root);
        assert_eq!(result, 42);
    }
    #[test]
    fn test_2() {
        let root = [-10, 9, 20, null, null, 15, 7];
        let result = binary_tree_max_path_sum(root);
        assert_eq!(result, 42);
    }
}