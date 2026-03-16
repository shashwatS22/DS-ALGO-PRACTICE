//! Copy List with Random Pointer
//! Difficulty: Medium
//!
//! Problem: A linked list where each node has a next and a random pointer (to any node or null). Make a deep copy.
//!
//! Example 1:
//!   Input:  head = [[7,null],[13,0],[11,4],[10,2],[1,0]]...
//!   Output: [[7,null],[13,0],[11,4],[10,2],[1,0]] (deep copy)
//!
//! Time: O(n), Space: O(1)
//!

pub fn copy_list_random_pointer() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = [[7,null],[13,0],[11,4],[10,2],[1,0]];
        let result = copy_list_random_pointer(head);
        assert_eq!(result, '[[7,null],[13,0],[11,4],[10,2],[1,0]]\n(deep copy)');
    }
    #[test]
    fn test_2() {
        let head = [[7,null],[13,0],[11,4],[10,2],[1,0]];
        let result = copy_list_random_pointer(head);
        assert_eq!(result, '[[7,null],[13,0],[11,4],[10,2],[1,0]]\n(deep copy)');
    }
}