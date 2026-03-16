//! Generate Parentheses
//! Difficulty: Medium
//!
//! Problem: Given n pairs of parentheses, generate all valid combinations.
//!
//! Example 1:
//!   Input:  n = 3...
//!   Output: ["((()))","(()())","(())()","()(())","()()()"]
//!
//! Time: O(4ⁿ/√n), Space: O(n)
//!

pub fn generate_parentheses() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 3;
        let result = generate_parentheses(n);
        assert_eq!(result, vec!['((()))', '(()())', '(())()', '()(())', '()()()']);
    }
    #[test]
    fn test_2() {
        let n = 3;
        let result = generate_parentheses(n);
        assert_eq!(result, vec!['((()))', '(()())', '(())()', '()(())', '()()()']);
    }
}