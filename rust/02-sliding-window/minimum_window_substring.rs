//! Minimum Window Substring
//! Difficulty: Hard
//!
//! Problem: Given strings s and t, return the minimum window in s that contains all characters of t. Return "" if no such window exists.
//!
//! Example 1:
//!   Input:  s = "ADOBECODEBANC" t = "ABC"...
//!   Output: "BANC"
//!
//! Time: O(n), Space: O(charset)
//!

pub fn minimum_window_substring() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "ADOBECODEBANC";
        let t = "ABC";
        let result = minimum_window_substring(s, t);
        assert_eq!(result, "BANC");
    }
    #[test]
    fn test_2() {
        let s = "ADOBECODEBANC";
        let t = "ABC";
        let result = minimum_window_substring(s, t);
        assert_eq!(result, "BANC");
    }
}