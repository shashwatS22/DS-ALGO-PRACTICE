//! Find the City With Smallest Number of Neighbors
//! Difficulty: Medium
//!
//! Problem: Given n cities and weighted edges, find the city with the fewest cities reachable within distanceThreshold. If tie, return the city with the largest number.
//!
//! Example 1:
//!   Input:  n=4, edges=[[0,1,3],[1,2,1],[1,3,4],[2,3,1]] distanceThreshold=4...
//!   Output: 3
//!
//! Time: O(V³), Space: O(V²)
//!

pub fn find_city_smallest_neighbors() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let edges = vec![[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]];
        let distanceThreshold = 4;
        let result = find_city_smallest_neighbors(n, edges, distanceThreshold);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let n = 4;
        let edges = vec![[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]];
        let distanceThreshold = 4;
        let result = find_city_smallest_neighbors(n, edges, distanceThreshold);
        assert_eq!(result, 3);
    }
}