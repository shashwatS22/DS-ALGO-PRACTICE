//! Minimum Insertions to Make String Palindrome
//! Difficulty: Hard
//!
//! Problem: Find the minimum number of characters to insert to make s a palindrome.
//!
//! Example 1:
//!   Input:  s = "zzazz"...
//!   Output: 0
//!
//! Example 2:
//!   Input:  s = "mbadm"...
//!   Output: 2
//!

pub fn min_insertions_palindrome() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "zzazz";
        let result = min_insertions_palindrome(s);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_2() {
        let s = "mbadm";
        let result = min_insertions_palindrome(s);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_3() {
        let s = "zzazz";
        let result = min_insertions_palindrome(s);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_edge_1() {
        let s = "mbadm";
        let result = min_insertions_palindrome(s);
        assert_eq!(result, 2);
    }
}