//! Super Pow
//! Difficulty: Medium
//!
//! Problem: Compute a^b mod 1337 where b is given as an array of digits.
//!
//! Example 1:
//!   Input:  a = 2, b = [1, 0]...
//!   Output: 1024
//!

pub fn super_pow() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let a = 2;
        let b = vec![1, 0];
        let result = super_pow(a, b);
        assert_eq!(result, 1024);
    }
    #[test]
    fn test_2() {
        let a = 2;
        let b = vec![1, 0];
        let result = super_pow(a, b);
        assert_eq!(result, 1024);
    }
}