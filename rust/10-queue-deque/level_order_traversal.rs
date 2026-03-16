//! Binary Tree Level Order Traversal
//! Difficulty: Easy
//!
//! Problem: Given the root of a binary tree, return the level-order traversal as a list of lists.
//!
//! Example 1:
//!   Input:  root = [3, 9, 20, null, null, 15, 7]...
//!   Output: [[3], [9, 20], [15, 7]]
//!
//! Time: O(n), Space: O(n)
//!

pub fn level_order_traversal() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = level_order_traversal(root);
        assert_eq!(result, vec!vec![vec![3], vec![9, 20], vec![15, 7]]);
    }
    #[test]
    fn test_2() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = level_order_traversal(root);
        assert_eq!(result, vec!vec![vec![3], vec![9, 20], vec![15, 7]]);
    }
}