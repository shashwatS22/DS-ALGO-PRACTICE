//! Palindrome Linked List
//! Difficulty: Medium
//!
//! Problem: Given a linked list, return true if it is a palindrome in O(n) time and O(1) space.
//!
//! Example 1:
//!   Input:  head = [1, 2, 2, 1]...
//!   Output: true
//!
//! Example 2:
//!   Input:  head = [1, 2]...
//!   Output: false
//!
//! Time: O(n), Space: O(1)
//!

pub fn palindrome_linked_list() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![1, 2, 2, 1];
        let result = palindrome_linked_list(head);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2];
        let result = palindrome_linked_list(head);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let head = vec![1, 2, 2, 1];
        let result = palindrome_linked_list(head);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let head = vec![1, 2];
        let result = palindrome_linked_list(head);
        assert_eq!(result, false);
    }
}