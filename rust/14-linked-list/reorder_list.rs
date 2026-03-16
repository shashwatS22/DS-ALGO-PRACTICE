//! Reorder List
//! Difficulty: Medium
//!
//! Problem: Given a linked list L0→L1→…→Ln, reorder it to L0→Ln→L1→Ln-1→L2→Ln-2→…
//!
//! Example 1:
//!   Input:  head = [1, 2, 3, 4]...
//!   Output: [1, 4, 2, 3]
//!
//! Time: O(n), Space: O(1)
//!

pub fn reorder_list() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let head = vec![1, 2, 3, 4];
        let result = reorder_list(head);
        assert_eq!(result, vec![1, 4, 2, 3]);
    }
    #[test]
    fn test_2() {
        let head = vec![1, 2, 3, 4];
        let result = reorder_list(head);
        assert_eq!(result, vec![1, 4, 2, 3]);
    }
}