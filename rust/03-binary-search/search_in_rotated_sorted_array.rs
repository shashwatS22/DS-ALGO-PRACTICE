//! Search in Rotated Sorted Array
//! Difficulty: Medium
//!
//! Problem: A sorted array was rotated at an unknown pivot. Given the rotated array and a target, return the index or -1.
//!
//! Example 1:
//!   Input:  nums = [4, 5, 6, 7, 0, 1, 2] target = 0...
//!   Output: 4
//!
//! Time: O(log n), Space: O(1)
//!

pub fn search_in_rotated_sorted_array(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![4, 5, 6, 7, 0, 1, 2];
        let target = 0;
        let result = search_in_rotated_sorted_array(nums, target);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let nums = vec![1];
        let target = 1;
        let result = search_in_rotated_sorted_array(nums, target);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_3() {
        let nums = vec![1];
        let target = 0;
        let result = search_in_rotated_sorted_array(nums, target);
        assert_eq!(result, -1);
    }
}