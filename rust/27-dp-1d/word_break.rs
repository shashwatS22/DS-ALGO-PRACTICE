//! Word Break
//! Difficulty: Medium
//!
//! Problem: Given a string and a wordDict, return true if s can be segmented into a space-separated sequence of dictionary words.
//!
//! Example 1:
//!   Input:  s = "leetcode" wordDict = ["leet","code"]...
//!   Output: true
//!
//! Time: O(n²), Space: O(n)
//!

pub fn word_break() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "leetcode";
        let wordDict = vec!['leet', 'code'];
        let result = word_break(s, wordDict);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s = "leetcode";
        let wordDict = vec!['leet', 'code'];
        let result = word_break(s, wordDict);
        assert_eq!(result, true);
    }
}