//! Accounts Merge
//! Difficulty: Medium
//!
//! Problem: Given a list of accounts (name + emails), merge accounts sharing at least one email. Return sorted merged accounts.
//!
//! Example 1:
//!   Input:  accounts = [   ["John","johnsmith@mail.com","john_newyork@mail.com"], ...
//!   Output: [   ["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.
//!
//! Time: O(n·k log n), Space: O(n)
//!

pub fn accounts_merge() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let accounts = [;
        let result = accounts_merge(accounts);
        assert_eq!(result, vec!vec![vec!['John', 'john00@mail.com', 'john_newyork@mail.com', 'johnsmith@mail.com'], vec!['Mary', 'mary@mail.com'], vec!['John', 'johnnybravo@mail.com']]);
    }
    #[test]
    fn test_2() {
        let accounts = [;
        let result = accounts_merge(accounts);
        assert_eq!(result, vec!vec![vec!['John', 'john00@mail.com', 'john_newyork@mail.com', 'johnsmith@mail.com'], vec!['Mary', 'mary@mail.com'], vec!['John', 'johnnybravo@mail.com']]);
    }
}