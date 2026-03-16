//! Minimum Depth of Binary Tree
//! Difficulty: Easy
//!
//! Problem: Return the minimum depth — the number of nodes along the shortest path from root to the nearest leaf.
//!
//! Example 1:
//!   Input:  root = [3, 9, 20, null, null, 15, 7]...
//!   Output: 2
//!

pub fn minimum_depth() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = minimum_depth(root);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = minimum_depth(root);
        assert_eq!(result, 2);
    }
}