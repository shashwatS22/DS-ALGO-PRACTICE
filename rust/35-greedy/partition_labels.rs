//! Partition Labels
//! Difficulty: Medium
//!
//! Problem: Partition string s into as many parts as possible so each letter appears in at most one part. Return the lengths.
//!
//! Example 1:
//!   Input:  s = "ababcbacadefegdehijhklij"...
//!   Output: [9, 7, 8]
//!
//! Time: O(n), Space: O(1)
//!

pub fn partition_labels() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "ababcbacadefegdehijhklij";
        let result = partition_labels(s);
        assert_eq!(result, vec![9, 7, 8]);
    }
    #[test]
    fn test_2() {
        let s = "ababcbacadefegdehijhklij";
        let result = partition_labels(s);
        assert_eq!(result, vec![9, 7, 8]);
    }
}