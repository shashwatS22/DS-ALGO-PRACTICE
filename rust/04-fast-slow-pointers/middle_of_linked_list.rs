//! Middle of the Linked List
//! Difficulty: Easy
//!
//! Problem: Given the head of a singly linked list, return the middle node. If two middle nodes exist, return the second.
//!
//! Example 1:
//!   Input:  head = [1, 2, 3, 4, 5]...
//!   Output: [3, 4, 5]  (node with value 3)
//!
//! Example 2:
//!   Input:  head = [1, 2, 3, 4, 5, 6]...
//!   Output: [4, 5, 6]  (second middle)
//!
//! Time: O(n), Space: O(1)
//!

pub fn middle_of_linked_list() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![1, 2, 3, 4, 5];
        let result = middle_of_linked_list(head);
        assert_eq!(result, '[3, 4, 5]  (node with value 3)');
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2, 3, 4, 5, 6];
        let result = middle_of_linked_list(head);
        assert_eq!(result, '[4, 5, 6]  (second middle)');
    }
    #[test]
    fn test_3() {
        let head = vec![1, 2, 3, 4, 5];
        let result = middle_of_linked_list(head);
        assert_eq!(result, '[3, 4, 5]  (node with value 3)');
    }
    #[test]
    fn test_edge_1() {
        let head = vec![1, 2, 3, 4, 5, 6];
        let result = middle_of_linked_list(head);
        assert_eq!(result, '[4, 5, 6]  (second middle)');
    }
}