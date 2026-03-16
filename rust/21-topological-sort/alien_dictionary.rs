//! Alien Dictionary
//! Difficulty: Hard
//!
//! Problem: Given a sorted list of alien language words, deduce the order of characters in that language.
//!
//! Example 1:
//!   Input:  words = ["wrt","wrf","er","ett","rftt"]...
//!   Output: "wertf"
//!
//! Time: O(C), Space: O(1)
//!

pub fn alien_dictionary() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let words = vec!['wrt', 'wrf', 'er', 'ett', 'rftt'];
        let result = alien_dictionary(words);
        assert_eq!(result, "wertf");
    }
    #[test]
    fn test_2() {
        let words = vec!['wrt', 'wrf', 'er', 'ett', 'rftt'];
        let result = alien_dictionary(words);
        assert_eq!(result, "wertf");
    }
}