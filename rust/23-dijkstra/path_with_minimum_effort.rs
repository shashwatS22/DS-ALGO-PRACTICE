//! Path With Minimum Effort
//! Difficulty: Medium
//!
//! Problem: In a 2D grid of heights, find a path from top-left to bottom-right minimizing the maximum absolute difference in heights between consecutive cells.
//!
//! Example 1:
//!   Input:  heights = [[1,2,2],[3,8,2],[5,3,5]]...
//!   Output: 2
//!
//! Time: O(mn log(mn)), Space: O(mn)
//!
//! Explanation: Path 1→3→5→3→5, max difference = 2.
//!

pub fn path_with_minimum_effort(heights: Vec<Vec<i32>>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let heights = vec![[1, 2, 2], [3, 8, 2], [5, 3, 5]];
        let result = path_with_minimum_effort(heights);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let heights = vec![[1, 2, 2], [3, 8, 2], [5, 3, 5]];
        let result = path_with_minimum_effort(heights);
        assert_eq!(result, 2);
    }
}