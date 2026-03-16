//! Single Number
//! Difficulty: Easy
//!
//! Problem: Every element appears twice except one. Find it without extra memory.
//!
//! Example 1:
//!   Input:  nums = [4, 1, 2, 1, 2]...
//!   Output: 4
//!
//! Time: O(n), Space: O(1)
//!

pub fn single_number(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![4, 1, 2, 1, 2];
        let result = single_number(nums);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let nums = vec![4, 1, 2, 1, 2];
        let result = single_number(nums);
        assert_eq!(result, 4);
    }
}