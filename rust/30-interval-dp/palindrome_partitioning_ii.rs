//! Palindrome Partitioning II (Min Cuts)
//! Difficulty: Hard
//!
//! Problem: Given a string, return the minimum number of cuts so each part is a palindrome.
//!
//! Example 1:
//!   Input:  s = "aab"...
//!   Output: 1
//!
//! Explanation: Cut: "aa" | "b".
//!

pub fn palindrome_partitioning_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "aab";
        let result = palindrome_partitioning_ii(s);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_2() {
        let s = "aab";
        let result = palindrome_partitioning_ii(s);
        assert_eq!(result, 1);
    }
}