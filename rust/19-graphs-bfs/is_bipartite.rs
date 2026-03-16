//! Is Graph Bipartite?
//! Difficulty: Medium
//!
//! Problem: Given an undirected graph, return true if it can be colored with 2 colors such that no two adjacent nodes share the same color.
//!
//! Example 1:
//!   Input:  graph = [[1,2,3],[0,2],[0,1,3],[0,2]]...
//!   Output: false
//!
//! Time: O(V+E), Space: O(V)
//!

pub fn is_bipartite() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let graph = vec![[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]];
        let result = is_bipartite(graph);
        assert_eq!(result, false);
    }
    #[test]
    fn test_2() {
        let graph = vec![[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]];
        let result = is_bipartite(graph);
        assert_eq!(result, false);
    }
}