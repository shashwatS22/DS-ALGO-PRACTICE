//! Container With Most Water
//! Difficulty: Medium
//!
//! Problem: Given n vertical lines where line i has height height[i], find two lines that together with the x-axis forms a container that holds the most water.
//!
//! Example 1:
//!   Input:  height = [1, 8, 6, 2, 5, 4, 8, 3, 7]...
//!   Output: 49
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: Lines at index 1 and 8 (heights 8 and 7), width = 7, min height = 7, area = 49.
//!

pub fn container_with_most_water() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let height = vec![1, 8, 6, 2, 5, 4, 8, 3, 7];
        let result = container_with_most_water(height);
        assert_eq!(result, 49);
    }
    #[test]
    fn test_2() {
        let height = vec![1, 1];
        let result = container_with_most_water(height);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let height = vec![1, 2, 1];
        let result = container_with_most_water(height);
        assert_eq!(result, 2);
    }
}