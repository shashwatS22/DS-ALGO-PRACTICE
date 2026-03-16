//! Word Ladder
//! Difficulty: Hard
//!
//! Problem: Given beginWord, endWord, and a wordList, return the number of words in the shortest transformation sequence from beginWord to endWord (change one letter at a time, each word must be in the list). Return 0 if no such sequence.
//!
//! Example 1:
//!   Input:  beginWord = "hit" endWord = "cog" wordList = ["hot","dot","dog","lot",...
//!   Output: 5
//!
//! Time: O(n·k²), Space: O(n)
//!
//! Explanation: hit → hot → dot → dog → cog (5 words).
//!

pub fn word_ladder() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let beginWord = "hit";
        let endWord = "cog";
        let wordList = vec!['hot', 'dot', 'dog', 'lot', 'log', 'cog'];
        let result = word_ladder(beginWord, endWord, wordList);
        assert_eq!(result, 5);
    }
    #[test]
    fn test_2() {
        let beginWord = "hit";
        let endWord = "cog";
        let wordList = vec!['hot', 'dot', 'dog', 'lot', 'log', 'cog'];
        let result = word_ladder(beginWord, endWord, wordList);
        assert_eq!(result, 5);
    }
}