//! Permutation in String
//! Difficulty: Medium
//!
//! Problem: Given strings s1 and s2, return true if s2 contains a permutation of s1 as a substring.
//!
//! Example 1:
//!   Input:  s1 = "ab" s2 = "eidbaooo"...
//!   Output: true
//!
//! Time: O(n), Space: O(charset)
//!
//! Explanation: s2 contains "ba" which is a permutation of "ab".
//!

pub fn permutation_in_string() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s1 = "ab";
        let s2 = "eidbaooo";
        let result = permutation_in_string(s1, s2);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s1 = "a";
        let s2 = "a";
        let result = permutation_in_string(s1, s2);
        assert_eq!(result, true);
    }
    #[test]
    fn test_3() {
        let s1 = "ab";
        let s2 = "a";
        let result = permutation_in_string(s1, s2);
        assert_eq!(result, false);
    }
}