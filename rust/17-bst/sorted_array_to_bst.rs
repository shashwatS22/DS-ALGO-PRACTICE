//! Convert Sorted Array to BST
//! Difficulty: Easy
//!
//! Problem: Given a sorted array in ascending order, construct a height-balanced BST.
//!
//! Example 1:
//!   Input:  nums = [-10, -3, 0, 5, 9]...
//!   Output: [0, -3, 9, -10, null, 5]  (one valid answer)
//!

pub fn sorted_array_to_bst(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![-10, -3, 0, 5, 9];
        let result = sorted_array_to_bst(nums);
        assert_eq!(result, '[0, -3, 9, -10, null, 5]  (one valid answer)');
    }
    #[test]
    fn test_2() {
        let nums = vec![-10, -3, 0, 5, 9];
        let result = sorted_array_to_bst(nums);
        assert_eq!(result, '[0, -3, 9, -10, null, 5]  (one valid answer)');
    }
}