//! Minimum Height Trees
//! Difficulty: Medium
//!
//! Problem: Given a tree (undirected connected graph with n-1 edges), find all root nodes that give the minimum height tree.
//!
//! Example 1:
//!   Input:  n = 4 edges = [[1,0],[1,2],[1,3]]...
//!   Output: [1]
//!
//! Time: O(V), Space: O(V)
//!

pub fn minimum_height_trees() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let edges = vec![[1, 0], [1, 2], [1, 3]];
        let result = minimum_height_trees(n, edges);
        assert_eq!(result, vec![1]);
    }
    #[test]
    fn test_2() {
        let n = 4;
        let edges = vec![[1, 0], [1, 2], [1, 3]];
        let result = minimum_height_trees(n, edges);
        assert_eq!(result, vec![1]);
    }
}