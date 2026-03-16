//! Implement Trie
//! Difficulty: Medium
//!
//! Problem: Implement a Trie with insert(word), search(word), and startsWith(prefix).
//!
//! Example 1:
//!   Input:  ["Trie","insert","search","search","startsWith","insert","search"] [[]...
//!   Output: [null, null, true, false, true, null, true]
//!

pub fn implement_trie() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = implement_trie();
        assert_eq!(result, '[null, null, true, false, true, null, true]');
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = implement_trie(n);
        assert_eq!(result, 0);
    }
}