//! All Pairs Shortest Path with Negative Edges
//! Difficulty: Hard
//!
//! Problem: Given a weighted directed graph (may have negative weights, no negative cycles), compute the shortest path between every pair of nodes.
//!
//! Example 1:
//!   Input:  n=4 edges=[[0,1,3],[0,3,7],[1,2,2],[2,3,1],[3,0,6],[3,1,1]]...
//!   Output: dist[0][2] = 5  (0→1→2) dist[3][2] = 3  (3→1→2) (full 4×4 matrix)
//!

pub fn all_pairs_shortest_path_negative() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let edges = vec![[0, 1, 3], [0, 3, 7], [1, 2, 2], [2, 3, 1], [3, 0, 6], [3, 1, 1]];
        let result = all_pairs_shortest_path_negative(n, edges);
        assert_eq!(result, 'dist[0][2] = 5  (0→1→2)\ndist[3][2] = 3  (3→1→2)\n(full 4×4 matrix)');
    }
    #[test]
    fn test_2() {
        let n = 4;
        let edges = vec![[0, 1, 3], [0, 3, 7], [1, 2, 2], [2, 3, 1], [3, 0, 6], [3, 1, 1]];
        let result = all_pairs_shortest_path_negative(n, edges);
        assert_eq!(result, 'dist[0][2] = 5  (0→1→2)\ndist[3][2] = 3  (3→1→2)\n(full 4×4 matrix)');
    }
}