//! Word Ladder

//!

//!
//! Time: O(n·k²), Space: O(n)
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
}