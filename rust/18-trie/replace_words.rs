//! Replace Words
//! Difficulty: Medium
//!
//! Problem: Given a dictionary of roots and a sentence, replace every word in the sentence with the shortest matching root. If no root matches, keep the word.
//!
//! Example 1:
//!   Input:  dictionary = ["cat","bat","rat"] sentence = "the cattle was rattled by...
//!   Output: "the cat was rat by the bat"
//!

pub fn replace_words() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let dictionary = vec!['cat', 'bat', 'rat'];
        let sentence = "the cattle was rattled by the battery";
        let result = replace_words(dictionary, sentence);
        assert_eq!(result, "the cat was rat by the bat");
    }
    #[test]
    fn test_2() {
        let dictionary = vec!['cat', 'bat', 'rat'];
        let sentence = "the cattle was rattled by the battery";
        let result = replace_words(dictionary, sentence);
        assert_eq!(result, "the cat was rat by the bat");
    }
}