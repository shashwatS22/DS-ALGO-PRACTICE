//! Missing Number
//! Difficulty: Easy
//!
//! Problem: Given an array containing n distinct numbers in range [0,n], find the missing number.
//!
//! Example 1:
//!   Input:  nums = [3, 0, 1]...
//!   Output: 2
//!
//! Time: O(n), Space: O(1)
//!

pub fn missing_number(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![3, 0, 1];
        let result = missing_number(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![3, 0, 1];
        let result = missing_number(nums);
        assert_eq!(result, 2);
    }
}