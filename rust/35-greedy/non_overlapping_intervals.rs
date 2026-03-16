//! Non-overlapping Intervals
//! Difficulty: Medium
//!
//! Problem: Return the minimum number of intervals to remove so the rest don't overlap.
//!
//! Example 1:
//!   Input:  intervals = [[1,2],[2,3],[3,4],[1,3]]...
//!   Output: 1
//!
//! Time: O(n log n), Space: O(1)
//!

pub fn non_overlapping_intervals() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let intervals = vec![[1, 2], [2, 3], [3, 4], [1, 3]];
        let result = non_overlapping_intervals(intervals);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_2() {
        let intervals = vec![[1, 2], [2, 3], [3, 4], [1, 3]];
        let result = non_overlapping_intervals(intervals);
        assert_eq!(result, 1);
    }
}