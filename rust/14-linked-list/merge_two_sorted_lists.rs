//! Merge Two Sorted Lists
//! Difficulty: Easy
//!
//! Problem: Merge two sorted linked lists into one sorted list and return its head.
//!
//! Example 1:
//!   Input:  list1 = [1, 2, 4] list2 = [1, 3, 4]...
//!   Output: [1, 1, 2, 3, 4, 4]
//!
//! Time: O(m+n), Space: O(1)
//!

pub fn merge_two_sorted_lists() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let list1 = vec![1, 2, 4];
        let list2 = vec![1, 3, 4];
        let result = merge_two_sorted_lists(list1, list2);
        assert_eq!(result, vec![1, 1, 2, 3, 4, 4]);
    }
    #[test]
    fn test_2() {
        let list1 = vec![1, 2, 4];
        let list2 = vec![1, 3, 4];
        let result = merge_two_sorted_lists(list1, list2);
        assert_eq!(result, vec![1, 1, 2, 3, 4, 4]);
    }
}