//! Contiguous Array
//! Difficulty: Medium
//!
//! Problem: Given a binary array, find the maximum length subarray with an equal number of 0s and 1s.
//!
//! Example 1:
//!   Input:  nums = [0, 1, 0]...
//!   Output: 2
//!
//! Example 2:
//!   Input:  nums = [0, 1, 0, 0, 1, 1, 0]...
//!   Output: 6
//!
//! Time: O(n), Space: O(n)
//!

pub fn contiguous_array(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![0, 1, 0];
        let result = contiguous_array(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![0, 1, 0, 0, 1, 1, 0];
        let result = contiguous_array(nums);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_3() {
        let nums = vec![0, 1, 0];
        let result = contiguous_array(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![0, 1, 0, 0, 1, 1, 0];
        let result = contiguous_array(nums);
        assert_eq!(result, 6);
    }
}