//! Median of Two Sorted Arrays
//! Difficulty: Hard
//!
//! Problem: Given two sorted arrays, find the median of the merged sorted array in O(log(m+n)).
//!
//! Example 1:
//!   Input:  nums1 = [1, 3] nums2 = [2]...
//!   Output: 2.0
//!
//! Example 2:
//!   Input:  nums1 = [1, 2] nums2 = [3, 4]...
//!   Output: 2.5
//!
//! Time: O(log(min(m,n))), Space: O(1)
//!

pub fn median_two_sorted_arrays(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums1 = vec![1, 3];
        let nums2 = vec![2];
        let result = median_two_sorted_arrays(nums1, nums2);
        assert_eq!(result, 2.0);
    }
    #[test]
    fn test_2() {
        let nums1 = vec![1, 2];
        let nums2 = vec![3, 4];
        let result = median_two_sorted_arrays(nums1, nums2);
        assert_eq!(result, 2.5);
    }
    #[test]
    fn test_3() {
        let nums1 = vec![1];
        let nums2 = vec![];
        let result = median_two_sorted_arrays(nums1, nums2);
        assert_eq!(result, 1.0);
    }
}