//! Search in BST
//! Difficulty: Easy
//!
//! Problem: Given the root of a BST and a value, return the subtree rooted at the node with that value. Return null if not found.
//!
//! Example 1:
//!   Input:  root = [4,2,7,1,3] val = 2...
//!   Output: [2, 1, 3]
//!

pub fn search_bst() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = vec![4, 2, 7, 1, 3];
        let val = 2;
        let result = search_bst(root, val);
        assert_eq!(result, vec![2, 1, 3]);
    }
    #[test]
    fn test_2() {
        let root = vec![4, 2, 7, 1, 3];
        let val = 2;
        let result = search_bst(root, val);
        assert_eq!(result, vec![2, 1, 3]);
    }
}