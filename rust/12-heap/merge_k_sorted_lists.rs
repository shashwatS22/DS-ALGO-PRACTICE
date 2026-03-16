//! Merge K Sorted Lists
//! Difficulty: Hard
//!
//! Problem: Merge k sorted linked lists and return one sorted list.
//!
//! Example 1:
//!   Input:  lists = [[1,4,5],[1,3,4],[2,6]]...
//!   Output: [1, 1, 2, 3, 4, 4, 5, 6]
//!
//! Time: O(n log k), Space: O(k)
//!

pub fn merge_k_sorted_lists() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let lists = vec![[1, 4, 5], [1, 3, 4], [2, 6]];
        let result = merge_k_sorted_lists(lists);
        assert_eq!(result, vec![1, 1, 2, 3, 4, 4, 5, 6]);
    }
    #[test]
    fn test_2() {
        let lists = vec![[1, 4, 5], [1, 3, 4], [2, 6]];
        let result = merge_k_sorted_lists(lists);
        assert_eq!(result, vec![1, 1, 2, 3, 4, 4, 5, 6]);
    }
}