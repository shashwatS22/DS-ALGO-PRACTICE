//! Jump Game VI
//! Difficulty: Medium
//!
//! Problem: You start at index 0. At each step you can jump at most k positions forward. The score is the sum of values at each visited index. Return the maximum score.
//!
//! Example 1:
//!   Input:  nums = [1, -1, -2, 4, -7, 3] k = 2...
//!   Output: 7
//!
//! Time: O(n), Space: O(k)
//!
//! Explanation: Path: 1 → -1 → 4 → 3 = 7.
//!

pub fn jump_game_vi(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, -1, -2, 4, -7, 3];
        let k = 2;
        let result = jump_game_vi(nums, k);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, -1, -2, 4, -7, 3];
        let k = 2;
        let result = jump_game_vi(nums, k);
        assert_eq!(result, 7);
    }
}