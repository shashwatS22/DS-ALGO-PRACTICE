//! Valid Anagram
//! Difficulty: Easy
//!
//! Problem: Given two strings s and t, return true if t is an anagram of s.
//!
//! Example 1:
//!   Input:  s = "anagram", t = "nagaram"...
//!   Output: true
//!
//! Example 2:
//!   Input:  s = "rat", t = "car"...
//!   Output: false
//!
//! Time: O(n), Space: O(1)
//!

pub fn valid_anagram() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "anagram";
        let t = "nagaram";
        let result = valid_anagram(s, t);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s = "rat";
        let t = "car";
        let result = valid_anagram(s, t);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let s = "anagram";
        let t = "nagaram";
        let result = valid_anagram(s, t);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let s = "rat";
        let t = "car";
        let result = valid_anagram(s, t);
        assert_eq!(result, false);
    }
}