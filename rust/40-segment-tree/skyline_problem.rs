//! The Skyline Problem
//! Difficulty: Hard
//!
//! Problem: Given buildings [left, right, height], compute the skyline (list of key points forming the silhouette).
//!
//! Example 1:
//!   Input:  buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]...
//!   Output: [[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]
//!

pub fn skyline_problem() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let buildings = vec![[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]];
        let result = skyline_problem(buildings);
        assert_eq!(result, vec!vec![vec![2, 10], vec![3, 15], vec![7, 12], vec![12, 0], vec![15, 10], vec![20, 8], vec![24, 0]]);
    }
    #[test]
    fn test_2() {
        let buildings = vec![[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]];
        let result = skyline_problem(buildings);
        assert_eq!(result, vec!vec![vec![2, 10], vec![3, 15], vec![7, 12], vec![12, 0], vec![15, 10], vec![20, 8], vec![24, 0]]);
    }
}