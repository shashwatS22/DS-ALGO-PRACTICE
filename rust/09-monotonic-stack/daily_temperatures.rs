//! Daily Temperatures
//! Difficulty: Medium
//!
//! Problem: Given daily temperatures, return an array where answer[i] is the number of days until a warmer temperature. 0 if no future warmer day.
//!
//! Example 1:
//!   Input:  temperatures = [73, 74, 75, 71, 69, 72, 76, 73]...
//!   Output: [1, 1, 4, 2, 1, 1, 0, 0]
//!
//! Time: O(n), Space: O(n)
//!

pub fn daily_temperatures() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let temperatures = vec![73, 74, 75, 71, 69, 72, 76, 73];
        let result = daily_temperatures(temperatures);
        assert_eq!(result, vec![1, 1, 4, 2, 1, 1, 0, 0]);
    }
    #[test]
    fn test_2() {
        let temperatures = vec![73, 74, 75, 71, 69, 72, 76, 73];
        let result = daily_temperatures(temperatures);
        assert_eq!(result, vec![1, 1, 4, 2, 1, 1, 0, 0]);
    }
}