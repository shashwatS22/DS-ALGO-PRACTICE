//! Palindrome Partitioning
//! Difficulty: Medium
//!
//! Problem: Partition s such that every substring is a palindrome. Return all possible partitionings.
//!
//! Example 1:
//!   Input:  s = "aab"...
//!   Output: [["a","a","b"],["aa","b"]]
//!
//! Time: O(n × 2ⁿ), Space: O(n)
//!

pub fn palindrome_partitioning() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "aab";
        let result = palindrome_partitioning(s);
        assert_eq!(result, vec!vec![vec!['a', 'a', 'b'], vec!['aa', 'b']]);
    }
    #[test]
    fn test_2() {
        let s = "aab";
        let result = palindrome_partitioning(s);
        assert_eq!(result, vec!vec![vec!['a', 'a', 'b'], vec!['aa', 'b']]);
    }
}