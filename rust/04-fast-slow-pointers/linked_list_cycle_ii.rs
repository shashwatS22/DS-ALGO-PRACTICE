//! Linked List Cycle II (Find Start)
//! Difficulty: Medium
//!
//! Problem: Given a linked list with a cycle, return the node where the cycle begins. Return null if no cycle.
//!
//! Example 1:
//!   Input:  head = [3, 2, 0, -4], pos = 1...
//!   Output: Node with value 2
//!
//! Time: O(n), Space: O(1)
//!

pub fn linked_list_cycle_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![3, 2, 0, -4];
        let pos = 1;
        let result = linked_list_cycle_ii(head, pos);
        assert_eq!(result, 'Node with value 2');
    }
    #[test]
    fn test_2() {
        let head = vec![3, 2, 0, -4];
        let pos = 1;
        let result = linked_list_cycle_ii(head, pos);
        assert_eq!(result, 'Node with value 2');
    }
}