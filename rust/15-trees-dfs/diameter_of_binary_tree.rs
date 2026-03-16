//! Diameter of Binary Tree
//! Difficulty: Easy
//!
//! Problem: The diameter is the length of the longest path between any two nodes (may not pass through root). Return the number of edges.
//!
//! Example 1:
//!   Input:  root = [1, 2, 3, 4, 5]...
//!   Output: 3
//!
//! Explanation: Path is 4→2→1→3 or 5→2→1→3, length 3.
//!

pub fn diameter_of_binary_tree() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = vec![1, 2, 3, 4, 5];
        let result = diameter_of_binary_tree(root);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let root = vec![1, 2, 3, 4, 5];
        let result = diameter_of_binary_tree(root);
        assert_eq!(result, 3);
    }
}