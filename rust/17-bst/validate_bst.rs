//! Validate Binary Search Tree
//! Difficulty: Medium
//!
//! Problem: Given the root of a binary tree, determine if it is a valid BST.
//!
//! Example 1:
//!   Input:  root = [5, 1, 4, null, null, 3, 6]...
//!   Output: false
//!
//! Explanation: Node 4 has right child 3 which is less than 4.
//!

pub fn validate_bst() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [5, 1, 4, null, null, 3, 6];
        let result = validate_bst(root);
        assert_eq!(result, false);
    }
    #[test]
    fn test_2() {
        let root = [5, 1, 4, null, null, 3, 6];
        let result = validate_bst(root);
        assert_eq!(result, false);
    }
}