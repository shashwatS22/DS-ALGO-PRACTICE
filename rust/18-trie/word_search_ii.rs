//! Word Search II
//! Difficulty: Hard
//!
//! Problem: Given an m×n board and a list of words, return all words on the board. Each cell used at most once per word.
//!
//! Example 1:
//!   Input:  board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f...
//!   Output: ["eat","oath"]
//!

pub fn word_search_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let board = vec![['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']];
        let words = vec!['oath', 'pea', 'eat', 'rain'];
        let result = word_search_ii(board, words);
        assert_eq!(result, vec!['eat', 'oath']);
    }
    #[test]
    fn test_2() {
        let board = vec![['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']];
        let words = vec!['oath', 'pea', 'eat', 'rain'];
        let result = word_search_ii(board, words);
        assert_eq!(result, vec!['eat', 'oath']);
    }
}