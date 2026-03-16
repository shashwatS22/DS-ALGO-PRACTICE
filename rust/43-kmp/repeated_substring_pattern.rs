//! Repeated Substring Pattern
//! Difficulty: Easy
//!
//! Problem: Return true if the string can be constructed by repeating a substring of it.
//!
//! Example 1:
//!   Input:  s = "abcabcabcabc"...
//!   Output: true
//!
//! Explanation: "abc" repeated 4 times.
//!

pub fn repeated_substring_pattern() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "abcabcabcabc";
        let result = repeated_substring_pattern(s);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s = "abcabcabcabc";
        let result = repeated_substring_pattern(s);
        assert_eq!(result, true);
    }
}