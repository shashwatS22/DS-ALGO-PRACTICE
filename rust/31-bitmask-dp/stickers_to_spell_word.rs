//! Stickers to Spell Word
//! Difficulty: Hard
//!
//! Problem: Given sticker strings (unlimited supply), find the minimum number of stickers to spell the target word. Return -1 if impossible.
//!
//! Example 1:
//!   Input:  stickers = ["with","example","science"] target = "thehat"...
//!   Output: 3
//!

pub fn stickers_to_spell_word() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let stickers = vec!['with', 'example', 'science'];
        let target = "thehat";
        let result = stickers_to_spell_word(stickers, target);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let stickers = vec!['with', 'example', 'science'];
        let target = "thehat";
        let result = stickers_to_spell_word(stickers, target);
        assert_eq!(result, 3);
    }
}