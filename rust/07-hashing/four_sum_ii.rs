//! 4Sum II
//! Difficulty: Medium
//!
//! Problem: Given four integer arrays each of length n, count how many tuples (i,j,k,l) satisfy nums1[i]+nums2[j]+nums3[k]+nums4[l] == 0.
//!
//! Example 1:
//!   Input:  nums1=[1,2], nums2=[-2,-1], nums3=[-1,2], nums4=[0,2]...
//!   Output: 2
//!
//! Time: O(n²), Space: O(n²)
//!

pub fn four_sum_ii(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums1 = vec![1, 2];
        let nums2 = vec![-2, -1];
        let nums3 = vec![-1, 2];
        let nums4 = vec![0, 2];
        let result = four_sum_ii(nums1, nums2, nums3, nums4);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums1 = vec![1, 2];
        let nums2 = vec![-2, -1];
        let nums3 = vec![-1, 2];
        let nums4 = vec![0, 2];
        let result = four_sum_ii(nums1, nums2, nums3, nums4);
        assert_eq!(result, 2);
    }
}