//! Find First and Last Position
//! Difficulty: Medium
//!
//! Problem: Given a sorted array and a target, find the starting and ending position of the target. Return [-1,-1] if not found.
//!
//! Example 1:
//!   Input:  nums = [5, 7, 7, 8, 8, 10] target = 8...
//!   Output: [3, 4]
//!
//! Time: O(log n), Space: O(1)
//!

pub fn find_first_last_position(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![5, 7, 7, 8, 8, 10];
        let target = 8;
        let result = find_first_last_position(nums, target);
        assert_eq!(result, vec![3, 4]);
    }
    #[test]
    fn test_2() {
        let nums = vec![5];
        let target = 5;
        let result = find_first_last_position(nums, target);
        assert_eq!(result, vec![0, 0]);
    }
    #[test]
    fn test_3() {
        let nums = vec![1, 2, 3];
        let target = 4;
        let result = find_first_last_position(nums, target);
        assert_eq!(result, vec![-1, -1]);
    }
}