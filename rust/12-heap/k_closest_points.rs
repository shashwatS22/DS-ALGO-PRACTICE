//! K Closest Points to Origin
//! Difficulty: Medium
//!
//! Problem: Given an array of points on an X-Y plane, return the k closest points to the origin.
//!
//! Example 1:
//!   Input:  points = [[1,3],[-2,2]] k = 1...
//!   Output: [[-2,2]]
//!
//! Time: O(n log k), Space: O(k)
//!
//! Explanation: Distance of [1,3] = √10, distance of [-2,2] = √8. Closer is [-2,2].
//!

pub fn k_closest_points() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let points = vec![[1, 3], [-2, 2]];
        let k = 1;
        let result = k_closest_points(points, k);
        assert_eq!(result, vec!vec![vec![-2, 2]]);
    }
    #[test]
    fn test_2() {
        let points = vec![[3, 3], [5, -1], [-2, 4]];
        let k = 2;
        let result = k_closest_points(points, k);
        assert_eq!(result, vec!vec![vec![3, 3], vec![-2, 4]]);
    }
}