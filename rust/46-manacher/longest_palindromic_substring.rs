//! Longest Palindromic Substring
//! Difficulty: Medium
//!
//! Problem: Return the longest palindromic substring. Solve in O(n) using Manacher's.
//!
//! Example 1:
//!   Input:  s = "babad"...
//!   Output: "bab"  (or "aba")
//!
//! Time: O(n), Space: O(n)
//!

pub fn longest_palindromic_substring() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "babad";
        let result = longest_palindromic_substring(s);
        assert_eq!(result, '"bab"  (or "aba")');
    }
    #[test]
    fn test_2() {
        let s = "babad";
        let result = longest_palindromic_substring(s);
        assert_eq!(result, '"bab"  (or "aba")');
    }
}