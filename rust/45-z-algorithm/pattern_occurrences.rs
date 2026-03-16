//! Pattern Occurrences in Text
//! Difficulty: Medium
//!
//! Problem: Find all starting indices where pattern appears in text using the Z-function. Return them in sorted order.
//!
//! Example 1:
//!   Input:  text = "aabaabaabaab" pattern = "aab"...
//!   Output: [0, 3, 6, 9]
//!

pub fn pattern_occurrences() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let text = "aabaabaabaab";
        let pattern = "aab";
        let result = pattern_occurrences(text, pattern);
        assert_eq!(result, vec![0, 3, 6, 9]);
    }
    #[test]
    fn test_2() {
        let text = "aabaabaabaab";
        let pattern = "aab";
        let result = pattern_occurrences(text, pattern);
        assert_eq!(result, vec![0, 3, 6, 9]);
    }
}