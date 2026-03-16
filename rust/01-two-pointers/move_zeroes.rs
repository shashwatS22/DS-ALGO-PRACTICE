//! Move Zeroes
//! Difficulty: Easy
//!
//! Problem: Move all 0s to the end while maintaining the relative order of non-zero elements. Do this in-place.
//!
//! Example 1:
//!   Input:  nums = [0, 1, 0, 3, 12]...
//!   Output: [1, 3, 12, 0, 0]
//!
//! Time: O(n), Space: O(1)
//!

pub fn move_zeroes(nums: &mut Vec<i32>) {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let mut nums = vec![0, 1, 0, 3, 12];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![1, 3, 12, 0, 0]);
    }
    #[test]
    fn test_2() {
        let mut nums = vec![0, 1, 0, 3, 12];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![1, 3, 12, 0, 0]);
    }
    #[test]
    fn test_3() {
        let mut nums = vec![];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![]);
    }
    #[test]
    fn test_edge_1() {
        let mut nums = vec![1];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![1]);
    }
    #[test]
    fn test_edge_2() {
        let mut nums = vec![0, 1];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![1, 0]);
    }
    #[test]
    fn test_edge_3() {
        let mut nums = vec![0, 0, 0];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![0, 0, 0]);
    }
    #[test]
    fn test_edge_4() {
        let mut nums = vec![1, 2, 3];
        move_zeroes(&mut nums);
        assert_eq!(nums, vec![1, 2, 3]);
    }
}