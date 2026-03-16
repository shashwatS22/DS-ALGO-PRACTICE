//! Basic Calculator II
//! Difficulty: Medium
//!
//! Problem: Implement a basic calculator to evaluate a string expression with +, -, *, / (integer division). No parentheses.
//!
//! Example 1:
//!   Input:  s = "3+2*2"...
//!   Output: 7
//!
//! Example 2:
//!   Input:  s = " 3/2 "...
//!   Output: 1
//!
//! Time: O(n), Space: O(n)
//!

pub fn basic_calculator_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "3+2*2";
        let result = basic_calculator_ii(s);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_2() {
        let s = " 3/2 ";
        let result = basic_calculator_ii(s);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let s = "3+2*2";
        let result = basic_calculator_ii(s);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_edge_1() {
        let s = " 3/2 ";
        let result = basic_calculator_ii(s);
        assert_eq!(result, 1);
    }
}