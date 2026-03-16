//! Numbers At Most N Given Digit Set
//! Difficulty: Hard
//!
//! Problem: Given a sorted array of digits (1–9) and n, return how many positive integers (using only those digits) are ≤ n.
//!
//! Example 1:
//!   Input:  digits = ["1","3","5","7"] n = 100...
//!   Output: 20
//!

pub fn numbers_at_most_n() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let digits = vec!['1', '3', '5', '7'];
        let n = 100;
        let result = numbers_at_most_n(digits, n);
        assert_eq!(result, 20);
    }
    #[test]
    fn test_2() {
        let digits = vec!['1', '3', '5', '7'];
        let n = 100;
        let result = numbers_at_most_n(digits, n);
        assert_eq!(result, 20);
    }
}