//! Squares of a Sorted Array
//! Difficulty: Easy
//!
//! Problem: Given an integer array sorted in non-decreasing order (may have negatives), return an array of the squares of each number, also in non-decreasing order.
//!
//! Example 1:
//!   Input:  nums = [-4, -1, 0, 3, 10]...
//!   Output: [0, 1, 9, 16, 100]
//!
//! Time: O(n), Space: O(n)
//!

pub fn squares_of_sorted_array(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-4, -1, 0, 3, 10];
        let result = squares_of_sorted_array(nums);
        assert_eq!(result, vec![0, 1, 9, 16, 100]);
    }
    #[test]
    fn test_2() {
        let nums = vec![0];
        let result = squares_of_sorted_array(nums);
        assert_eq!(result, vec![0]);
    }
    #[test]
    fn test_3() {
        let nums = vec![-1, 0, 1];
        let result = squares_of_sorted_array(nums);
        assert_eq!(result, vec![0, 1, 1]);
    }
}