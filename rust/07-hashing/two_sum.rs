//! Two Sum
//! Difficulty: Easy
//!
//! Problem: Given an array and target, return indices of the two numbers that add to the target. Exactly one solution exists.
//!
//! Example 1:
//!   Input:  nums = [2, 7, 11, 15] target = 9...
//!   Output: [0, 1]
//!
//! Time: O(n), Space: O(n)
//!

pub fn two_sum(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![2, 7, 11, 15];
        let target = 9;
        let result = two_sum(nums, target);
        assert_eq!(result, vec![0, 1]);
    }
    #[test]
    fn test_2() {
        let nums = vec![2, 7, 11, 15];
        let target = 9;
        let result = two_sum(nums, target);
        assert_eq!(result, vec![0, 1]);
    }
}