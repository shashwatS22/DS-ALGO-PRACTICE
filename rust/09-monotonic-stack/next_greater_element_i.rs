//! Next Greater Element I
//! Difficulty: Easy
//!
//! Problem: nums1 is a subset of nums2. For each element in nums1, find the first greater element to its right in nums2. Return -1 if none exists.
//!
//! Example 1:
//!   Input:  nums1 = [4, 1, 2] nums2 = [1, 3, 4, 2]...
//!   Output: [-1, 3, -1]
//!
//! Time: O(n), Space: O(n)
//!

pub fn next_greater_element_i(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums1 = vec![4, 1, 2];
        let nums2 = vec![1, 3, 4, 2];
        let result = next_greater_element_i(nums1, nums2);
        assert_eq!(result, vec![-1, 3, -1]);
    }
    #[test]
    fn test_2() {
        let nums1 = vec![4, 1, 2];
        let nums2 = vec![1, 3, 4, 2];
        let result = next_greater_element_i(nums1, nums2);
        assert_eq!(result, vec![-1, 3, -1]);
    }
}