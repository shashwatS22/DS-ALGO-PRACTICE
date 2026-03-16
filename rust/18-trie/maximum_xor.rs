//! Maximum XOR of Two Numbers (XOR Trie)
//! Difficulty: Hard
//!
//! Problem: Given an integer array, find the maximum result of nums[i] XOR nums[j] where i ≠ j.
//!
//! Example 1:
//!   Input:  nums = [3, 10, 5, 25, 2, 8]...
//!   Output: 28
//!
//! Explanation: 5 XOR 25 = 28.
//!

pub fn maximum_xor(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![3, 10, 5, 25, 2, 8];
        let result = maximum_xor(nums);
        assert_eq!(result, 28);
    }
    #[test]
    fn test_2() {
        let nums = vec![3, 10, 5, 25, 2, 8];
        let result = maximum_xor(nums);
        assert_eq!(result, 28);
    }
}