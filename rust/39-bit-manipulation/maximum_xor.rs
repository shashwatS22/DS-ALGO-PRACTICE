//! Maximum XOR of Two Numbers
//! Difficulty: Hard
//!
//! Problem: Given an integer array, find the maximum XOR of any two elements using a trie.
//!
//! Example 1:
//!   Input:  nums = [3, 10, 5, 25, 2, 8]...
//!   Output: 28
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