//! Find the Duplicate Number
//! Difficulty: Medium
//!
//! Problem: Given an array of n+1 integers where each integer is in [1,n], find the duplicate without modifying the array and using O(1) extra space.
//!
//! Example 1:
//!   Input:  nums = [1, 3, 4, 2, 2]...
//!   Output: 2
//!
//! Example 2:
//!   Input:  nums = [3, 1, 3, 4, 2]...
//!   Output: 3
//!
//! Time: O(n), Space: O(1)
//!

pub fn find_duplicate_number(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 3, 4, 2, 2];
        let result = find_duplicate_number(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![3, 1, 3, 4, 2];
        let result = find_duplicate_number(nums);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_3() {
        let nums = vec![1, 3, 4, 2, 2];
        let result = find_duplicate_number(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![3, 1, 3, 4, 2];
        let result = find_duplicate_number(nums);
        assert_eq!(result, 3);
    }
}