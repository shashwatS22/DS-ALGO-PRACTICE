//! Jump Game
//! Difficulty: Medium
//!
//! Problem: Given nums[i] = max jump length at index i, return true if you can reach the last index.
//!
//! Example 1:
//!   Input:  nums = [2, 3, 1, 1, 4]...
//!   Output: true
//!
//! Example 2:
//!   Input:  nums = [3, 2, 1, 0, 4]...
//!   Output: false
//!
//! Time: O(n), Space: O(1)
//!

pub fn jump_game(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![2, 3, 1, 1, 4];
        let result = jump_game(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let nums = vec![3, 2, 1, 0, 4];
        let result = jump_game(nums);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let nums = vec![2, 3, 1, 1, 4];
        let result = jump_game(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let nums = vec![3, 2, 1, 0, 4];
        let result = jump_game(nums);
        assert_eq!(result, false);
    }
}