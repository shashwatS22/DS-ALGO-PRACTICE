//! Minimum Cost Tree From Leaf Values
//! Difficulty: Medium
//!
//! Problem: Given an array, build a binary tree where leaf nodes are the array values. Each non-leaf node's value = product of its two largest leaves in its subtrees. Minimize the sum of all non-leaf values.
//!
//! Example 1:
//!   Input:  arr = [6, 2, 4]...
//!   Output: 32
//!
//! Explanation: Tree: 6×4=24 (root), 2×4=8 → 24+8=32.
//!

pub fn min_cost_tree_leaf_values() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let arr = vec![6, 2, 4];
        let result = min_cost_tree_leaf_values(arr);
        assert_eq!(result, 32);
    }
    #[test]
    fn test_2() {
        let arr = vec![6, 2, 4];
        let result = min_cost_tree_leaf_values(arr);
        assert_eq!(result, 32);
    }
}