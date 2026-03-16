//! Two Sum II (Sorted Array)
//! Difficulty: Easy
//!
//! Problem: Given a 1-indexed sorted array and a target, return the indices of the two numbers that add up to the target. Exactly one solution exists.
//!
//! Example 1:
//!   Input:  numbers = [2, 7, 11, 15] target = 9...
//!   Output: [1, 2]
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: numbers[1] + numbers[2] = 2 + 7 = 9.
//!

pub fn two_sum_ii(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let numbers = vec![2, 7, 11, 15];
        let target = 9;
        let result = two_sum_ii(numbers, target);
        assert_eq!(result, vec![1, 2]);
    }
    #[test]
    fn test_2() {
        let numbers = vec![1, 2];
        let target = 3;
        let result = two_sum_ii(numbers, target);
        assert_eq!(result, vec![1, 2]);
    }
    #[test]
    fn test_3() {
        let numbers = vec![1, 2, 3, 4];
        let target = 7;
        let result = two_sum_ii(numbers, target);
        assert_eq!(result, vec![3, 4]);
    }
}