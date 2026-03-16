//! Count of Integers
//! Difficulty: Hard
//!
//! Problem: Given two strings num1 and num2, and min_sum and max_sum, count integers in [num1, num2] whose digit sum is between min_sum and max_sum inclusive. Return mod 10^9+7.
//!
//! Example 1:
//!   Input:  num1="1", num2="12" min_sum=1, max_sum=8...
//!   Output: 11
//!

pub fn count_of_integers() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let num1 = "1";
        let num2 = "12";
        let min_sum = 1;
        let max_sum = 8;
        let result = count_of_integers(num1, num2, min_sum, max_sum);
        assert_eq!(result, 11);
    }
    #[test]
    fn test_2() {
        let num1 = "1";
        let num2 = "12";
        let min_sum = 1;
        let max_sum = 8;
        let result = count_of_integers(num1, num2, min_sum, max_sum);
        assert_eq!(result, 11);
    }
}