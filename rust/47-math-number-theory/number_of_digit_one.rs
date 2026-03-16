//! Number of Digit One
//! Difficulty: Hard
//!
//! Problem: Count the total number of digit 1 appearing in all non-negative integers ≤ n.
//!
//! Example 1:
//!   Input:  n = 13...
//!   Output: 6
//!
//! Explanation: 1, 10, 11, 12, 13 contain 1s. Count: 1+1+2+1+1=6.
//!

pub fn number_of_digit_one() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 13;
        let result = number_of_digit_one(n);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_2() {
        let n = 13;
        let result = number_of_digit_one(n);
        assert_eq!(result, 6);
    }
}