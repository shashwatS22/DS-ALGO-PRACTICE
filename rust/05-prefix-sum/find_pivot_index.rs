//! Find Pivot Index
//! Difficulty: Easy
//!
//! Problem: Find the leftmost index where the sum of all numbers to its left equals the sum to its right.
//!
//! Example 1:
//!   Input:  nums = [1, 7, 3, 6, 5, 6]...
//!   Output: 3
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: Left sum = 1+7+3 = 11, right sum = 5+6 = 11.
//!

pub fn find_pivot_index(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 7, 3, 6, 5, 6];
        let result = find_pivot_index(nums);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 7, 3, 6, 5, 6];
        let result = find_pivot_index(nums);
        assert_eq!(result, 3);
    }
}