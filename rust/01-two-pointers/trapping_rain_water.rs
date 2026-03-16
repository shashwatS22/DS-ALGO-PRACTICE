//! Trapping Rain Water
//! Difficulty: Hard
//!
//! Problem: Given n non-negative integers representing an elevation map, compute how much water it can trap after raining.
//!
//! Example 1:
//!   Input:  height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]...
//!   Output: 6
//!
//! Time: O(n), Space: O(1)
//!

pub fn trapping_rain_water() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let height = vec![0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1];
        let result = trapping_rain_water(height);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_2() {
        let height = vec![1];
        let result = trapping_rain_water(height);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_3() {
        let height = vec![1, 2, 1];
        let result = trapping_rain_water(height);
        assert_eq!(result, 0);
    }
}