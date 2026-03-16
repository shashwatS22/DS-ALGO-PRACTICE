//! Single Number II
//! Difficulty: Medium
//!
//! Problem: Every element appears three times except one. Find it in O(1) space.
//!
//! Example 1:
//!   Input:  nums = [2, 2, 3, 2]...
//!   Output: 3
//!

pub fn single_number_ii(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![2, 2, 3, 2];
        let result = single_number_ii(nums);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let nums = vec![2, 2, 3, 2];
        let result = single_number_ii(nums);
        assert_eq!(result, 3);
    }
}