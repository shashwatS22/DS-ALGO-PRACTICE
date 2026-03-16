//! Kth Smallest Element in BST
//! Difficulty: Medium
//!
//! Problem: Given the root of a BST and k, return the kth smallest value.
//!
//! Example 1:
//!   Input:  root = [3, 1, 4, null, 2] k = 1...
//!   Output: 1
//!

pub fn kth_smallest_bst() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3, 1, 4, null, 2];
        let k = 1;
        let result = kth_smallest_bst(root, k);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_2() {
        let root = [3, 1, 4, null, 2];
        let k = 1;
        let result = kth_smallest_bst(root, k);
        assert_eq!(result, 1);
    }
}