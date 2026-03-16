//! Jump Game II
//! Difficulty: Medium
//!
//! Problem: Given an array where nums[i] is the max jump from that position, return the minimum number of jumps to reach the last index.
//!
//! Example 1:
//!   Input:  nums = [2, 3, 1, 1, 4]...
//!   Output: 2
//!
//! Time: O(n), Space: O(1)
//!

pub fn jump_game_ii(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![2, 3, 1, 1, 4];
        let result = jump_game_ii(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![2, 3, 1, 1, 4];
        let result = jump_game_ii(nums);
        assert_eq!(result, 2);
    }
}