//! Find Median from Data Stream
//! Difficulty: Hard
//!

//!
//! Example 1:
//!   Input:  ["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"] ...
//!   Output: [null, null, null, 1.5, null, 2.0]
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
        assert_eq!(result, '[null, null, null, 1.5, null, 2.0]');
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = find_median_data_stream(n);
        assert_eq!(result, 0);
    }
}