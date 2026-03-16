//! Critical Connections in Network
//! Difficulty: Hard
//!
//! Problem: Given n servers and connections, find all critical connections (bridges) whose removal disconnects the network.
//!
//! Example 1:
//!   Input:  n = 4 connections = [[0,1],[1,2],[2,0],[1,3]]...
//!   Output: [[1,3]]
//!
//! Time: O(V+E), Space: O(V)
//!

pub fn critical_connections() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let connections = vec![[0, 1], [1, 2], [2, 0], [1, 3]];
        let result = critical_connections(n, connections);
        assert_eq!(result, vec!vec![vec![1, 3]]);
    }
    #[test]
    fn test_2() {
        let n = 4;
        let connections = vec![[0, 1], [1, 2], [2, 0], [1, 3]];
        let result = critical_connections(n, connections);
        assert_eq!(result, vec!vec![vec![1, 3]]);
    }
}