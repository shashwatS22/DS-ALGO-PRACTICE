//! Longest Repeating Character Replacement
//! Difficulty: Medium
//!
//! Problem: Given a string and integer k, you can replace at most k characters. Return the length of the longest substring containing the same letter after replacements.
//!
//! Example 1:
//!   Input:  s = "AABABBA" k = 1...
//!   Output: 4
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: Replace the one 'B' in "AABA" or "ABBA" to get "AAAA" or "BBBB" of length 4.
//!

pub fn longest_repeating_character_replacement() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "AABABBA";
        let k = 1;
        let result = longest_repeating_character_replacement(s, k);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let s = "A";
        let k = 0;
        let result = longest_repeating_character_replacement(s, k);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let s = "AB";
        let k = 1;
        let result = longest_repeating_character_replacement(s, k);
        assert_eq!(result, 2);
    }
}