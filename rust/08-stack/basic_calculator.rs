//! Basic Calculator (with parentheses)
//! Difficulty: Hard
//!
//! Problem: Implement a calculator to evaluate a string expression with +, -, and parentheses.
//!
//! Example 1:
//!   Input:  s = "(1+(4+5+2)-3)+(6+8)"...
//!   Output: 23
//!
//! Time: O(n), Space: O(n)
//!

pub fn basic_calculator() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "(1+(4+5+2)-3)+(6+8)";
        let result = basic_calculator(s);
        assert_eq!(result, 23);
    }
    #[test]
    fn test_2() {
        let s = "(1+(4+5+2)-3)+(6+8)";
        let result = basic_calculator(s);
        assert_eq!(result, 23);
    }
}