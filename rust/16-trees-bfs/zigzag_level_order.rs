//! Binary Tree Zigzag Level Order
//! Difficulty: Medium
//!
//! Problem: Return level-order traversal alternating left-to-right and right-to-left at each level.
//!
//! Example 1:
//!   Input:  root = [3, 9, 20, null, null, 15, 7]...
//!   Output: [[3], [20, 9], [15, 7]]
//!

pub fn zigzag_level_order() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = zigzag_level_order(root);
        assert_eq!(result, vec!vec![vec![3], vec![20, 9], vec![15, 7]]);
    }
    #[test]
    fn test_2() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = zigzag_level_order(root);
        assert_eq!(result, vec!vec![vec![3], vec![20, 9], vec![15, 7]]);
    }
}