//! Linked List Random Node
//! Difficulty: Medium
//!
//! Problem: Given a singly linked list, return a random node's value such that each node is equally likely. The list size is unknown.
//!
//! Example 1:
//!   Input:  head = [1, 2, 3] getRandom() called multiple times...
//!   Output: Each of 1, 2, 3 returned with probability 1/3
//!

pub fn linked_list_random_node() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![1, 2, 3];
        let result = linked_list_random_node(head);
        assert_eq!(result, 'Each of 1, 2, 3 returned with probability 1/3');
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2, 3];
        let result = linked_list_random_node(head);
        assert_eq!(result, 'Each of 1, 2, 3 returned with probability 1/3');
    }
}