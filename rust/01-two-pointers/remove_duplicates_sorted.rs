//! Remove Duplicates from Sorted Array
//! Difficulty: Easy
//!
//! Problem: Given a sorted array, remove duplicates in-place so each element appears only once. Return the count of unique elements. The first k elements of the array should hold the result.
//!
//! Example 1:
//!   Input:  nums = [1, 1, 2, 3, 3, 4]...
//!   Output: k = 4, nums = [1, 2, 3, 4, _, _]
//!
//! Time: O(n), Space: O(1)
//!

pub fn remove_duplicates_sorted(nums: &mut Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let mut nums = vec![1, 1, 2, 3, 3, 4];
        let result = remove_duplicates_sorted(&mut nums);
        assert_eq!(result, 4);
        assert_eq!(&nums[..result], vec![1, 2, 3, 4].as_slice());
    }
    #[test]
    fn test_2() {
        let mut nums = vec![1];
        let result = remove_duplicates_sorted(&mut nums);
        assert_eq!(result, 1);
        assert_eq!(&nums[..result], vec![1].as_slice());
    }
    #[test]
    fn test_3() {
        let mut nums = vec![1, 2, 3];
        let result = remove_duplicates_sorted(&mut nums);
        assert_eq!(result, 3);
        assert_eq!(&nums[..result], vec![1, 2, 3].as_slice());
    }
}