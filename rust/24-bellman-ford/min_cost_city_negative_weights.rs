//! Minimum Cost to Reach City (Negative Weights)
//! Difficulty: Hard
//!
//! Problem: Given a directed graph with possible negative edge weights and a source, find shortest distances to all nodes. Detect if a negative cycle exists.
//!
//! Example 1:
//!   Input:  n=5, edges=[[0,1,-1],[0,2,4],[1,2,3],[1,3,2],[1,4,2],[3,2,5],[3,1,1],[...
//!   Output: dist = [0, -1, 2, -2, 1]
//!

pub fn min_cost_city_negative_weights() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 5;
        let edges = vec![[0, 1, -1], [0, 2, 4], [1, 2, 3], [1, 3, 2], [1, 4, 2], [3, 2, 5], [3, 1, 1], [4, 3, -3]];
        let src = 0;
        let result = min_cost_city_negative_weights(n, edges, src);
        assert_eq!(result, 'dist = [0, -1, 2, -2, 1]');
    }
    #[test]
    fn test_2() {
        let n = 5;
        let edges = vec![[0, 1, -1], [0, 2, 4], [1, 2, 3], [1, 3, 2], [1, 4, 2], [3, 2, 5], [3, 1, 1], [4, 3, -3]];
        let src = 0;
        let result = min_cost_city_negative_weights(n, edges, src);
        assert_eq!(result, 'dist = [0, -1, 2, -2, 1]');
    }
}