//! Merge Intervals
//! Difficulty: Medium
//!
//! Problem: Given an array of intervals, merge all overlapping ones.
//!
//! Example 1:
//!   Input:  intervals = [[1,3],[2,6],[8,10],[15,18]]...
//!   Output: [[1,6],[8,10],[15,18]]
//!
//! Time: O(n log n), Space: O(n)
//!

pub fn merge_intervals() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let intervals = vec![[1, 3], [2, 6], [8, 10], [15, 18]];
        let result = merge_intervals(intervals);
        assert_eq!(result, vec!vec![vec![1, 6], vec![8, 10], vec![15, 18]]);
    }
    #[test]
    fn test_2() {
        let intervals = vec![[1, 3], [2, 6], [8, 10], [15, 18]];
        let result = merge_intervals(intervals);
        assert_eq!(result, vec!vec![vec![1, 6], vec![8, 10], vec![15, 18]]);
    }
}