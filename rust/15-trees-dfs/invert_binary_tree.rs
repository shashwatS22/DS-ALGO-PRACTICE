//! Invert Binary Tree
//! Difficulty: Easy
//!
//! Problem: Given the root, invert the binary tree (mirror it).
//!
//! Example 1:
//!   Input:  root = [4, 2, 7, 1, 3, 6, 9]...
//!   Output: [4, 7, 2, 9, 6, 3, 1]
//!

pub fn invert_binary_tree() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = vec![4, 2, 7, 1, 3, 6, 9];
        let result = invert_binary_tree(root);
        assert_eq!(result, vec![4, 7, 2, 9, 6, 3, 1]);
    }
    #[test]
    fn test_2() {
        let root = vec![4, 2, 7, 1, 3, 6, 9];
        let result = invert_binary_tree(root);
        assert_eq!(result, vec![4, 7, 2, 9, 6, 3, 1]);
    }
}