//! Burst Balloons
//! Difficulty: Hard
//!
//! Problem: n balloons each with a number. Burst them one at a time; you earn nums[left] × nums[i] × nums[right] coins. Maximize total coins.
//!
//! Example 1:
//!   Input:  nums = [3, 1, 5, 8]...
//!   Output: 167
//!
//! Explanation: Burst 1→3→5→8: 3×1×5 + 3×5×8 + 1×3×8 + 1×8×1 = 167.
//!

pub fn burst_balloons(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![3, 1, 5, 8];
        let result = burst_balloons(nums);
        assert_eq!(result, 167);
    }
    #[test]
    fn test_2() {
        let nums = vec![3, 1, 5, 8];
        let result = burst_balloons(nums);
        assert_eq!(result, 167);
    }
}