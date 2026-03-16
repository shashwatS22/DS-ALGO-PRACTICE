//! Min Cost to Connect All Points
//! Difficulty: Medium
//!
//! Problem: Given n points on a 2D plane, find the minimum cost to connect all points where cost = Manhattan distance. Each point can be connected via a path.
//!
//! Example 1:
//!   Input:  points = [[0,0],[2,2],[3,10],[5,2],[7,0]]...
//!   Output: 20
//!
//! Time: O(n² log n), Space: O(n)
//!

pub fn min_cost_connect_points() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let points = vec![[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]];
        let result = min_cost_connect_points(points);
        assert_eq!(result, 20);
    }
    #[test]
    fn test_2() {
        let points = vec![[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]];
        let result = min_cost_connect_points(points);
        assert_eq!(result, 20);
    }
}