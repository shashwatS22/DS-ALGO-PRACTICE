//! Contains Duplicate
//! Difficulty: Easy
//!
//! Problem: Return true if any value appears at least twice in the array.
//!
//! Example 1:
//!   Input:  nums = [1, 2, 3, 1]...
//!   Output: true
//!
//! Time: O(n), Space: O(n)
//!

pub fn contains_duplicate(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 3, 1];
        let result = contains_duplicate(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 3, 1];
        let result = contains_duplicate(nums);
        assert_eq!(result, true);
    }
}