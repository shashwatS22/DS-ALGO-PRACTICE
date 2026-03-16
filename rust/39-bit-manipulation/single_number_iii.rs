//! Single Number III
//! Difficulty: Medium
//!
//! Problem: Every element appears twice except two. Find both numbers.
//!
//! Example 1:
//!   Input:  nums = [1, 2, 1, 3, 2, 5]...
//!   Output: [3, 5]
//!

pub fn single_number_iii(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 1, 3, 2, 5];
        let result = single_number_iii(nums);
        assert_eq!(result, vec![3, 5]);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 1, 3, 2, 5];
        let result = single_number_iii(nums);
        assert_eq!(result, vec![3, 5]);
    }
}