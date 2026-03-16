//! Valid Parentheses
//! Difficulty: Easy
//!
//! Problem: Given a string containing only '(', ')', '{', '}', '[', ']', return true if the input string is valid (brackets are correctly matched and nested).
//!
//! Example 1:
//!   Input:  s = "()[]{}"...
//!   Output: true
//!
//! Example 2:
//!   Input:  s = "([)]"...
//!   Output: false
//!
//! Time: O(n), Space: O(n)
//!

pub fn valid_parentheses() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "()[]{}";
        let result = valid_parentheses(s);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s = "([)]";
        let result = valid_parentheses(s);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let s = "()[]{}";
        let result = valid_parentheses(s);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let s = "([)]";
        let result = valid_parentheses(s);
        assert_eq!(result, false);
    }
}