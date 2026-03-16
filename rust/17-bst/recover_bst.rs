//! Recover Binary Search Tree
//! Difficulty: Hard
//!
//! Problem: Two nodes in the BST are swapped by mistake. Recover the tree without changing its structure.
//!
//! Example 1:
//!   Input:  root = [1, 3, null, null, 2]...
//!   Output: [3, 1, null, null, 2]
//!

pub fn recover_bst() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [1, 3, null, null, 2];
        let result = recover_bst(root);
        assert_eq!(result, '[3, 1, null, null, 2]');
    }
    #[test]
    fn test_2() {
        let root = [1, 3, null, null, 2];
        let result = recover_bst(root);
        assert_eq!(result, '[3, 1, null, null, 2]');
    }
}