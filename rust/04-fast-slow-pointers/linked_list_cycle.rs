//! Linked List Cycle
//! Difficulty: Easy
//!
//! Problem: Given a linked list, return true if it contains a cycle.
//!
//! Example 1:
//!   Input:  head = [3, 2, 0, -4], pos = 1  (tail connects to node at index 1)...
//!   Output: true
//!
//! Example 2:
//!   Input:  head = [1, 2], pos = -1  (no cycle)...
//!   Output: false
//!
//! Time: O(n), Space: O(1)
//!

pub fn linked_list_cycle() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![3, 2, 0, -4];
        let pos = 1  (tail connects to node at index 1);
        let result = linked_list_cycle(head, pos);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2];
        let pos = -1  (no cycle);
        let result = linked_list_cycle(head, pos);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let head = vec![3, 2, 0, -4];
        let pos = 1  (tail connects to node at index 1);
        let result = linked_list_cycle(head, pos);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let head = vec![1, 2];
        let pos = -1  (no cycle);
        let result = linked_list_cycle(head, pos);
        assert_eq!(result, false);
    }
}