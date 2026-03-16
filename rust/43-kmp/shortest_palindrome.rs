//! Shortest Palindrome
//! Difficulty: Hard
//!
//! Problem: Given a string s, add the fewest characters in front to make it a palindrome.
//!
//! Example 1:
//!   Input:  s = "aacecaaa"...
//!   Output: "aaacecaaa"
//!

pub fn shortest_palindrome() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "aacecaaa";
        let result = shortest_palindrome(s);
        assert_eq!(result, "aaacecaaa");
    }
    #[test]
    fn test_2() {
        let s = "abcd";
        let result = shortest_palindrome(s);
        assert_eq!(result, "dcbabcd");
    }
}