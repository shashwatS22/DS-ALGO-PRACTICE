//! K Closest Points to Origin
//! Difficulty: Medium
//!

//!
//! Example 1:
//!   Input:  points = [[3,3],[5,-1],[-2,4]] k = 2...
//!   Output: [[3,3],[-2,4]]
//!
//! Time: O(n log k), Space: O(k)
//!

pub fn k_closest_points() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let points = vec![[3, 3], [5, -1], [-2, 4]];
        let k = 2;
        let result = k_closest_points(points, k);
        assert_eq!(result, vec!vec![vec![3, 3], vec![-2, 4]]);
    }
    #[test]
    fn test_2() {
        let points = vec![[3, 3], [5, -1], [-2, 4]];
        let k = 2;
        let result = k_closest_points(points, k);
        assert_eq!(result, vec!vec![vec![3, 3], vec![-2, 4]]);
    }
}