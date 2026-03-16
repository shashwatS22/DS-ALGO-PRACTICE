//! Minimum Number of K Consecutive Bit Flips
//! Difficulty: Hard
//!
//! Problem: Given a binary array and k, in each move you choose k consecutive elements and flip them all. Return the minimum number of flips to make all values 1, or -1 if impossible.
//!
//! Example 1:
//!   Input:  nums = [0, 0, 0, 1, 0, 1, 1, 0] k = 3...
//!   Output: 3
//!
//! Time: O(n), Space: O(1)
//!

pub fn min_k_consecutive_bit_flips(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![0, 0, 0, 1, 0, 1, 1, 0];
        let k = 3;
        let result = min_k_consecutive_bit_flips(nums, k);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let nums = vec![0, 0, 0, 1, 0, 1, 1, 0];
        let k = 3;
        let result = min_k_consecutive_bit_flips(nums, k);
        assert_eq!(result, 3);
    }
}