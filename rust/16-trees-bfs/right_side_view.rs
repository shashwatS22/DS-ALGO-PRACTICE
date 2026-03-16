//! Binary Tree Right Side View
//! Difficulty: Medium
//!
//! Problem: Given the root, return values of nodes visible from the right side (rightmost node at each level).
//!
//! Example 1:
//!   Input:  root = [1, 2, 3, null, 5, null, 4]...
//!   Output: [1, 3, 4]
//!

pub fn right_side_view() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [1, 2, 3, null, 5, null, 4];
        let result = right_side_view(root);
        assert_eq!(result, vec![1, 3, 4]);
    }
    #[test]
    fn test_2() {
        let root = [1, 2, 3, null, 5, null, 4];
        let result = right_side_view(root);
        assert_eq!(result, vec![1, 3, 4]);
    }
}