//! Shortest Palindrome (Z-function approach)
//! Difficulty: Hard
//!
//! Problem: Same as KMP Q3, but solve using the Z-function.
//!
//! Example 1:
//!   Input:  s = "abcd"...
//!   Output: "dcbabcd"
//!

pub fn shortest_palindrome() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "abcd";
        let result = shortest_palindrome(s);
        assert_eq!(result, "dcbabcd");
    }
    #[test]
    fn test_2() {
        let s = "abcd";
        let result = shortest_palindrome(s);
        assert_eq!(result, "dcbabcd");
    }
}