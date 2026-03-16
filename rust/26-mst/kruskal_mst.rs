//! Kruskal's MST (Generic)
//! Difficulty: Medium
//!
//! Problem: Given n nodes and weighted edges, find the total weight of the minimum spanning tree.
//!
//! Example 1:
//!   Input:  n=4 edges=[[0,1,1],[0,2,4],[1,2,2],[1,3,5],[2,3,1]]...
//!   Output: 4  (edges: 0-1=1, 2-3=1, 1-2=2)
//!
//! Time: O(E log E), Space: O(V)
//!

pub fn kruskal_mst() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let edges = vec![[0, 1, 1], [0, 2, 4], [1, 2, 2], [1, 3, 5], [2, 3, 1]];
        let result = kruskal_mst(n, edges);
        assert_eq!(result, '4  (edges: 0-1=1, 2-3=1, 1-2=2)');
    }
    #[test]
    fn test_2() {
        let n = 4;
        let edges = vec![[0, 1, 1], [0, 2, 4], [1, 2, 2], [1, 3, 5], [2, 3, 1]];
        let result = kruskal_mst(n, edges);
        assert_eq!(result, '4  (edges: 0-1=1, 2-3=1, 1-2=2)');
    }
}