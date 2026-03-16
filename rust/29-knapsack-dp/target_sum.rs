//! Target Sum
//! Difficulty: Medium
//!
//! Problem: Given nums and target, assign '+' or '-' to each num. Return the count of ways to reach the target sum.
//!
//! Example 1:
//!   Input:  nums = [1, 1, 1, 1, 1] target = 3...
//!   Output: 5
//!
//! Time: O(n × sum), Space: O(sum)
//!

pub fn target_sum(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 1, 1, 1, 1];
        let target = 3;
        let result = target_sum(nums, target);
        assert_eq!(result, 5);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 1, 1, 1, 1];
        let target = 3;
        let result = target_sum(nums, target);
        assert_eq!(result, 5);
    }
}