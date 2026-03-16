//! Find Median from Data Stream
//! Difficulty: Hard
//!
//! Problem: Design a data structure that supports addNum(num) and findMedian(). findMedian returns the median of all numbers added so far.
//!
//! Example 1:
//!   Input:  addNum(1) → addNum(2) → findMedian() → addNum(3) → findMedian()...
//!   Output: 1.5, 2.0
//!
//! Time: O(log n) per op, Space: O(n)
//!

pub fn find_median_data_stream() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = find_median_data_stream();
        assert_eq!(result, (1.5, 2.0));
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = find_median_data_stream(n);
        assert_eq!(result, 0);
    }
}