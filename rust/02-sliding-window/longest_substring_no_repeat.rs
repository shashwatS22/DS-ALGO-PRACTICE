//! Longest Substring Without Repeating Characters
//! Difficulty: Medium
//!
//! Problem: Given a string, find the length of the longest substring without any repeating characters.
//!
//! Example 1:
//!   Input:  s = "abcabcbb"...
//!   Output: 3
//!
//! Example 2:
//!   Input:  s = "bbbbb"...
//!   Output: 1
//!
//! Time: O(n), Space: O(charset)
//!
//! Explanation: "abc" is the longest substring without repeating characters.
//!

pub fn longest_substring_no_repeat() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "abcabcbb";
        let result = longest_substring_no_repeat(s);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let s = "bbbbb";
        let result = longest_substring_no_repeat(s);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let s = "";
        let result = longest_substring_no_repeat(s);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_edge_1() {
        let s = "a";
        let result = longest_substring_no_repeat(s);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_edge_2() {
        let s = "aa";
        let result = longest_substring_no_repeat(s);
        assert_eq!(result, 1);
    }
}