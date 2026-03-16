//! Valid Palindrome
//! Difficulty: Easy
//!
//! Problem: Given a string, return true if it reads the same after keeping only alphanumeric characters and converting to lowercase.
//!
//! Example 1:
//!   Input:  s = "A man, a plan, a canal: Panama"...
//!   Output: true
//!
//! Example 2:
//!   Input:  s = "race a car"...
//!   Output: false
//!
//! Time: O(n), Space: O(1)
//!

pub fn valid_palindrome() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "A man, a plan, a canal: Panama";
        let result = valid_palindrome(s);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s = "race a car";
        let result = valid_palindrome(s);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let s = "";
        let result = valid_palindrome(s);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let s = "a";
        let result = valid_palindrome(s);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_2() {
        let s = "ab";
        let result = valid_palindrome(s);
        assert_eq!(result, false);
    }
}