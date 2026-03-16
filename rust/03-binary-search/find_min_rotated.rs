//! Find Minimum in Rotated Sorted Array
//! Difficulty: Medium
//!
//! Problem: Given a rotated sorted array of unique elements, find the minimum element.
//!
//! Example 1:
//!   Input:  nums = [3, 4, 5, 1, 2]...
//!   Output: 1
//!
//! Time: O(log n), Space: O(1)
//!

pub fn find_min_rotated(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![3, 4, 5, 1, 2];
        let result = find_min_rotated(nums);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_2() {
        let nums = vec![1];
        let result = find_min_rotated(nums);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let nums = vec![2, 1];
        let result = find_min_rotated(nums);
        assert_eq!(result, 1);
    }
}