//! Construct Quad Tree
//! Difficulty: Medium
//!
//! Problem: Build a quad tree from an n×n binary grid by recursively dividing it. A leaf node represents a uniform region.
//!
//! Example 1:
//!   Input:  grid = [[0,1],[1,0]]...
//!   Output: [[0,1],[1,0],[1,1],[1,1],[1,0]]
//!

pub fn construct_quad_tree() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let grid = vec![[0, 1], [1, 0]];
        let result = construct_quad_tree(grid);
        assert_eq!(result, vec!vec![vec![0, 1], vec![1, 0], vec![1, 1], vec![1, 1], vec![1, 0]]);
    }
    #[test]
    fn test_2() {
        let grid = vec![[0, 1], [1, 0]];
        let result = construct_quad_tree(grid);
        assert_eq!(result, vec!vec![vec![0, 1], vec![1, 0], vec![1, 1], vec![1, 1], vec![1, 0]]);
    }
}