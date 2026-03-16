//! Largest Rectangle in Histogram
//! Difficulty: Hard
//!
//! Problem: Given an array of bar heights, find the area of the largest rectangle that can be formed within the histogram.
//!
//! Example 1:
//!   Input:  heights = [2, 1, 5, 6, 2, 3]...
//!   Output: 10
//!
//! Time: O(n), Space: O(n)
//!
//! Explanation: Rectangle of height 5 and width 2 (bars at index 2 and 3).
//!

pub fn largest_rectangle_histogram(heights: Vec<Vec<i32>>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let heights = vec![2, 1, 5, 6, 2, 3];
        let result = largest_rectangle_histogram(heights);
        assert_eq!(result, 10);
    }
    #[test]
    fn test_2() {
        let heights = vec![2, 1, 5, 6, 2, 3];
        let result = largest_rectangle_histogram(heights);
        assert_eq!(result, 10);
    }
}