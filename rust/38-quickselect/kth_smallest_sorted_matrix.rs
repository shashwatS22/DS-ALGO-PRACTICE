//! Kth Smallest Element in Sorted Matrix
//! Difficulty: Medium
//!
//! Problem: Given an n×n matrix where each row and column is sorted, find the kth smallest element.
//!
//! Example 1:
//!   Input:  matrix = [[1,5,9],[10,11,13],[12,13,15]] k = 8...
//!   Output: 13
//!

pub fn kth_smallest_sorted_matrix() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let matrix = vec![[1, 5, 9], [10, 11, 13], [12, 13, 15]];
        let k = 8;
        let result = kth_smallest_sorted_matrix(matrix, k);
        assert_eq!(result, 13);
    }
    #[test]
    fn test_2() {
        let matrix = vec![[1, 5, 9], [10, 11, 13], [12, 13, 15]];
        let k = 8;
        let result = kth_smallest_sorted_matrix(matrix, k);
        assert_eq!(result, 13);
    }
}