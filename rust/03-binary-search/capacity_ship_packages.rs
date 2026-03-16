//! Capacity To Ship Packages
//! Difficulty: Medium
//!
//! Problem: Given package weights and days, find the minimum ship capacity so all packages ship within given days (maintaining order).
//!
//! Example 1:
//!   Input:  weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] days = 5...
//!   Output: 15
//!
//! Time: O(n log range), Space: O(1)
//!

pub fn capacity_ship_packages() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let weights = vec![1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
        let days = 5;
        let result = capacity_ship_packages(weights, days);
        assert_eq!(result, 15);
    }
    #[test]
    fn test_2() {
        let weights = vec![1];
        let days = 1;
        let result = capacity_ship_packages(weights, days);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let weights = vec![1, 2, 3];
        let days = 3;
        let result = capacity_ship_packages(weights, days);
        assert_eq!(result, 3);
    }
}