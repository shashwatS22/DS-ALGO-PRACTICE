//! Group Anagrams
//! Difficulty: Medium
//!
//! Problem: Given an array of strings, group the anagrams together.
//!
//! Example 1:
//!   Input:  strs = ["eat","tea","tan","ate","nat","bat"]...
//!   Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
//!
//! Time: O(n·k log k), Space: O(n)
//!

pub fn group_anagrams() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let strs = vec!['eat', 'tea', 'tan', 'ate', 'nat', 'bat'];
        let result = group_anagrams(strs);
        assert_eq!(result, vec!vec![vec!['bat'], vec!['nat', 'tan'], vec!['ate', 'eat', 'tea']]);
    }
    #[test]
    fn test_2() {
        let strs = vec!['eat', 'tea', 'tan', 'ate', 'nat', 'bat'];
        let result = group_anagrams(strs);
        assert_eq!(result, vec!vec![vec!['bat'], vec!['nat', 'tan'], vec!['ate', 'eat', 'tea']]);
    }
}