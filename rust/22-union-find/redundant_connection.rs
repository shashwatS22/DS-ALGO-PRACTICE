//! Redundant Connection
//! Difficulty: Medium
//!
//! Problem: In a tree with one extra edge, find the edge that forms the cycle. Return the last such edge in the input.
//!
//! Example 1:
//!   Input:  edges = [[1,2],[1,3],[2,3]]...
//!   Output: [2,3]
//!
//! Time: O(n), Space: O(n)
//!

pub fn redundant_connection() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let edges = vec![[1, 2], [1, 3], [2, 3]];
        let result = redundant_connection(edges);
        assert_eq!(result, vec![2, 3]);
    }
    #[test]
    fn test_2() {
        let edges = vec![[1, 2], [1, 3], [2, 3]];
        let result = redundant_connection(edges);
        assert_eq!(result, vec![2, 3]);
    }
}