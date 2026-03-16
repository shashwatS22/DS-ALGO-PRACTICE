//! House Robber
//! Difficulty: Medium
//!
//! Problem: Rob houses along a street without robbing two adjacent houses. Return the maximum amount you can rob.
//!
//! Example 1:
//!   Input:  nums = [2, 7, 9, 3, 1]...
//!   Output: 12
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: Rob houses 1, 3, 5 (2+9+1=12).
//!

pub fn house_robber(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![2, 7, 9, 3, 1];
        let result = house_robber(nums);
        assert_eq!(result, 12);
    }
    #[test]
    fn test_2() {
        let nums = vec![2, 7, 9, 3, 1];
        let result = house_robber(nums);
        assert_eq!(result, 12);
    }
}