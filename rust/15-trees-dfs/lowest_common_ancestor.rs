//! Lowest Common Ancestor
//! Difficulty: Medium
//!
//! Problem: Given a binary tree and two nodes p and q, find their lowest common ancestor.
//!
//! Example 1:
//!   Input:  root = [3,5,1,6,2,0,8,null,null,7,4] p = 5, q = 1...
//!   Output: 3
//!
//! Example 2:
//!   Input:  p = 5, q = 4...
//!   Output: 5
//!

pub fn lowest_common_ancestor() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3,5,1,6,2,0,8,null,null,7,4];
        let p = 5;
        let q = 1;
        let result = lowest_common_ancestor(root, p, q);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let p = 5;
        let q = 4;
        let result = lowest_common_ancestor(p, q);
        assert_eq!(result, 5);
    }
    #[test]
    fn test_3() {
        let root = [3,5,1,6,2,0,8,null,null,7,4];
        let p = 5;
        let q = 1;
        let result = lowest_common_ancestor(root, p, q);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_edge_1() {
        let p = 5;
        let q = 4;
        let result = lowest_common_ancestor(p, q);
        assert_eq!(result, 5);
    }
}