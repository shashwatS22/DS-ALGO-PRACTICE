//! Sort an Array
//! Difficulty: Medium
//!
//! Problem: Sort an array in ascending order using merge sort (not built-in sort).
//!
//! Example 1:
//!   Input:  nums = [5, 2, 3, 1]...
//!   Output: [1, 2, 3, 5]
//!

pub fn sort_array(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![5, 2, 3, 1];
        let result = sort_array(nums);
        assert_eq!(result, vec![1, 2, 3, 5]);
    }
    #[test]
    fn test_2() {
        let nums = vec![5, 1, 1, 2, 0, 0];
        let result = sort_array(nums);
        assert_eq!(result, vec![0, 0, 1, 1, 2, 5]);
    }
}