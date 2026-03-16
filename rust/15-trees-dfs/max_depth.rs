//! Maximum Depth of Binary Tree
//! Difficulty: Easy
//!
//! Problem: Given the root of a binary tree, return its maximum depth.
//!
//! Example 1:
//!   Input:  root = [3, 9, 20, null, null, 15, 7]...
//!   Output: 3
//!

pub fn max_depth() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = max_depth(root);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = max_depth(root);
        assert_eq!(result, 3);
    }
}