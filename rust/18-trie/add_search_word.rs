//! Add and Search Word
//! Difficulty: Medium
//!
//! Problem: Design a data structure that supports addWord(word) and search(word) where '.' can match any letter.
//!
//! Example 1:
//!   Input:  ["WordDictionary","addWord","addWord","addWord","search","search","sea...
//!   Output: [null,null,null,null,false,true,true,true]
//!

pub fn add_search_word() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = add_search_word();
        assert_eq!(result, '[null,null,null,null,false,true,true,true]');
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = add_search_word(n);
        assert_eq!(result, 0);
    }
}