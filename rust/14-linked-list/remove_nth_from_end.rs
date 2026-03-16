//! Remove Nth Node From End
//! Difficulty: Medium
//!
//! Problem: Given a linked list and n, remove the nth node from the end and return the head.
//!
//! Example 1:
//!   Input:  head = [1, 2, 3, 4, 5] n = 2...
//!   Output: [1, 2, 3, 5]
//!
//! Time: O(n), Space: O(1)
//!

pub fn remove_nth_from_end() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![1, 2, 3, 4, 5];
        let n = 2;
        let result = remove_nth_from_end(head, n);
        assert_eq!(result, vec![1, 2, 3, 5]);
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2, 3, 4, 5];
        let n = 2;
        let result = remove_nth_from_end(head, n);
        assert_eq!(result, vec![1, 2, 3, 5]);
    }
}