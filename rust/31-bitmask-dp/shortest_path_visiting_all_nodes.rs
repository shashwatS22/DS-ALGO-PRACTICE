//! Shortest Path Visiting All Nodes
//! Difficulty: Hard
//!
//! Problem: Given an undirected graph with n nodes, find the shortest path that visits every node (can revisit).
//!
//! Example 1:
//!   Input:  graph = [[1,2,3],[0],[0],[0]]...
//!   Output: 4
//!

pub fn shortest_path_visiting_all_nodes() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let graph = vec![[1, 2, 3], [0], [0], [0]];
        let result = shortest_path_visiting_all_nodes(graph);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let graph = vec![[1, 2, 3], [0], [0], [0]];
        let result = shortest_path_visiting_all_nodes(graph);
        assert_eq!(result, 4);
    }
}