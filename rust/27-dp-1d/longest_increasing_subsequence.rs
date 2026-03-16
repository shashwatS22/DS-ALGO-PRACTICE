//! Longest Increasing Subsequence
//! Difficulty: Medium
//!
//! Problem: Return the length of the longest strictly increasing subsequence.
//!
//! Example 1:
//!   Input:  nums = [10, 9, 2, 5, 3, 7, 101, 18]...
//!   Output: 4
//!
//! Time: O(n log n), Space: O(n)
//!
//! Explanation: [2,3,7,101] or [2,5,7,101].
//!

pub fn longest_increasing_subsequence(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![10, 9, 2, 5, 3, 7, 101, 18];
        let result = longest_increasing_subsequence(nums);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let nums = vec![10, 9, 2, 5, 3, 7, 101, 18];
        let result = longest_increasing_subsequence(nums);
        assert_eq!(result, 4);
    }
}