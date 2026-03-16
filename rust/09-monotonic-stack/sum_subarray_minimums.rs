//! Sum of Subarray Minimums
//! Difficulty: Hard
//!
//! Problem: Given an array, find the sum of min(b) over every subarray b. Return the answer modulo 10^9+7.
//!
//! Example 1:
//!   Input:  arr = [3, 1, 2, 4]...
//!   Output: 17
//!
//! Time: O(n), Space: O(n)
//!
//! Explanation: Subarrays and their minimums: [3]=3, [1]=1, [2]=2, [4]=4, [3,1]=1, [1,2]=1, [2,4]=2, [3,1,2]=1, [1,2,4]=1, [3,1,2,4]=1. Sum = 17.
//!

pub fn sum_subarray_minimums() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let arr = vec![3, 1, 2, 4];
        let result = sum_subarray_minimums(arr);
        assert_eq!(result, 17);
    }
    #[test]
    fn test_2() {
        let arr = vec![3, 1, 2, 4];
        let result = sum_subarray_minimums(arr);
        assert_eq!(result, 17);
    }
}