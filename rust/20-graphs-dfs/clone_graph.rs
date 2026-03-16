//! Clone Graph
//! Difficulty: Medium
//!
//! Problem: Given a reference to a node in a connected undirected graph, return a deep copy.
//!
//! Example 1:
//!   Input:  adjList = [[2,4],[1,3],[2,4],[1,3]]...
//!   Output: [[2,4],[1,3],[2,4],[1,3]]  (deep copy)
//!
//! Time: O(V+E), Space: O(V)
//!

pub fn clone_graph() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let adjList = vec![[2, 4], [1, 3], [2, 4], [1, 3]];
        let result = clone_graph(adjList);
        assert_eq!(result, '[[2,4],[1,3],[2,4],[1,3]]  (deep copy)');
    }
    #[test]
    fn test_2() {
        let adjList = vec![[2, 4], [1, 3], [2, 4], [1, 3]];
        let result = clone_graph(adjList);
        assert_eq!(result, '[[2,4],[1,3],[2,4],[1,3]]  (deep copy)');
    }
}