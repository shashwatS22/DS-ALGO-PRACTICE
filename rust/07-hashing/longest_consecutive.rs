//! Longest Consecutive Sequence
//! Difficulty: Medium
//!
//! Problem: Given an unsorted array of integers, return the length of the longest consecutive elements sequence in O(n).
//!
//! Example 1:
//!   Input:  nums = [100, 4, 200, 1, 3, 2]...
//!   Output: 4
//!
//! Time: O(n), Space: O(n)
//!
//! Explanation: [1,2,3,4] is the longest consecutive sequence.
//!

pub fn longest_consecutive(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![100, 4, 200, 1, 3, 2];
        let result = longest_consecutive(nums);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let nums = vec![100, 4, 200, 1, 3, 2];
        let result = longest_consecutive(nums);
        assert_eq!(result, 4);
    }
}