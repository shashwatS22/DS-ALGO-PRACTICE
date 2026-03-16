//! Sort Colors (Dutch National Flag)
//! Difficulty: Medium
//!
//! Problem: Given an array with only 0s, 1s, and 2s, sort it in-place in a single pass.
//!
//! Example 1:
//!   Input:  nums = [2, 0, 2, 1, 1, 0]...
//!   Output: [0, 0, 1, 1, 2, 2]
//!
//! Time: O(n), Space: O(1)
//!

pub fn sort_colors(nums: &mut Vec<i32>) {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let mut nums = vec![2, 0, 2, 1, 1, 0];
        sort_colors(&mut nums);
        assert_eq!(nums, vec![0, 0, 1, 1, 2, 2]);
    }
    #[test]
    fn test_2() {
        let mut nums = vec![0];
        sort_colors(&mut nums);
        assert_eq!(nums, vec![0]);
    }
    #[test]
    fn test_3() {
        let mut nums = vec![1, 0];
        sort_colors(&mut nums);
        assert_eq!(nums, vec![0, 1]);
    }
    #[test]
    fn test_edge_1() {
        let mut nums = vec![1, 1, 1];
        sort_colors(&mut nums);
        assert_eq!(nums, vec![1, 1, 1]);
    }
}