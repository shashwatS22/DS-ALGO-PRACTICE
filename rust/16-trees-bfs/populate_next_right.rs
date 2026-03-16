//! Populating Next Right Pointers
//! Difficulty: Medium
//!
//! Problem: Fill each node's next pointer to its right neighbor at the same level. Use O(1) extra space (no queue — use already-set pointers). Perfect binary tree guaranteed.
//!
//! Example 1:
//!   Input:  root = [1,2,3,4,5,6,7]...
//!   Output: [1→#, 2→3→#, 4→5→6→7→#]
//!

pub fn populate_next_right() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = vec![1, 2, 3, 4, 5, 6, 7];
        let result = populate_next_right(root);
        assert_eq!(result, '[1→#, 2→3→#, 4→5→6→7→#]');
    }
    #[test]
    fn test_2() {
        let root = vec![1, 2, 3, 4, 5, 6, 7];
        let result = populate_next_right(root);
        assert_eq!(result, '[1→#, 2→3→#, 4→5→6→7→#]');
    }
}