//! Factorial Trailing Zeroes
//! Difficulty: Medium
//!
//! Problem: Return the number of trailing zeroes in n!
//!
//! Example 1:
//!   Input:  n = 25...
//!   Output: 6
//!
//! Explanation: Count factors of 5: 5+1=6 (25 contributes 2).
//!

pub fn factorial_trailing_zeroes() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 25;
        let result = factorial_trailing_zeroes(n);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_2() {
        let n = 25;
        let result = factorial_trailing_zeroes(n);
        assert_eq!(result, 6);
    }
}