//! Reverse Linked List
//! Difficulty: Easy
//!
//! Problem: Reverse a singly linked list. Return the new head.
//!
//! Example 1:
//!   Input:  head = [1, 2, 3, 4, 5]...
//!   Output: [5, 4, 3, 2, 1]
//!
//! Time: O(n), Space: O(1)
//!

pub fn reverse_linked_list() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![1, 2, 3, 4, 5];
        let result = reverse_linked_list(head);
        assert_eq!(result, vec![5, 4, 3, 2, 1]);
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2, 3, 4, 5];
        let result = reverse_linked_list(head);
        assert_eq!(result, vec![5, 4, 3, 2, 1]);
    }
}