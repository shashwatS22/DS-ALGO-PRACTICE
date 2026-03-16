//! Longest Common Subsequence
//! Difficulty: Medium
//!
//! Problem: Return the length of the longest subsequence common to both strings.
//!
//! Example 1:
//!   Input:  text1 = "abcde" text2 = "ace"...
//!   Output: 3
//!
//! Time: O(mn), Space: O(mn)
//!
//! Explanation: LCS is "ace".
//!

pub fn longest_common_subsequence() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let text1 = "abcde";
        let text2 = "ace";
        let result = longest_common_subsequence(text1, text2);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let text1 = "abcde";
        let text2 = "ace";
        let result = longest_common_subsequence(text1, text2);
        assert_eq!(result, 3);
    }
}