//! Binary Search
//! Difficulty: Easy
//!
//! Problem: Given a sorted array of distinct integers and a target, return the index of the target. Return -1 if not found.
//!
//! Example 1:
//!   Input:  nums = [-1, 0, 3, 5, 9, 12] target = 9...
//!   Output: 4
//!
//! Time: O(log n), Space: O(1)
//!

pub fn binary_search(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-1, 0, 3, 5, 9, 12];
        let target = 9;
        let result = binary_search(nums, target);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let nums = vec![5];
        let target = 5;
        let result = binary_search(nums, target);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_3() {
        let nums = vec![5];
        let target = 3;
        let result = binary_search(nums, target);
        assert_eq!(result, -1);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![1, 2, 3];
        let target = 1;
        let result = binary_search(nums, target);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_edge_2() {
        let nums = vec![1, 2, 3];
        let target = 3;
        let result = binary_search(nums, target);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_3() {
        let nums = vec![1, 2, 4];
        let target = 3;
        let result = binary_search(nums, target);
        assert_eq!(result, -1);
    }
}