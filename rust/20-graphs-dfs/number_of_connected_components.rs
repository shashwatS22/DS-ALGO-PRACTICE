//! Number of Connected Components
//! Difficulty: Medium
//!
//! Problem: Given n nodes and edges in an undirected graph, return the number of connected components.
//!
//! Example 1:
//!   Input:  n = 5 edges = [[0,1],[1,2],[3,4]]...
//!   Output: 2
//!
//! Time: O(V+E), Space: O(V)
//!

pub fn number_of_connected_components() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 5;
        let edges = vec![[0, 1], [1, 2], [3, 4]];
        let result = number_of_connected_components(n, edges);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let n = 5;
        let edges = vec![[0, 1], [1, 2], [3, 4]];
        let result = number_of_connected_components(n, edges);
        assert_eq!(result, 2);
    }
}