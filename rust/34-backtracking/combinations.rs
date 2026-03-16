//! Combinations
//! Difficulty: Medium
//!
//! Problem: Given n and k, return all possible combinations of k numbers from [1..n].
//!
//! Example 1:
//!   Input:  n = 4, k = 2...
//!   Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
//!
//! Time: O(C(n,k)), Space: O(k)
//!

pub fn combinations() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 4;
        let k = 2;
        let result = combinations(n, k);
        assert_eq!(result, vec!vec![vec![1, 2], vec![1, 3], vec![1, 4], vec![2, 3], vec![2, 4], vec![3, 4]]);
    }
    #[test]
    fn test_2() {
        let n = 4;
        let k = 2;
        let result = combinations(n, k);
        assert_eq!(result, vec!vec![vec![1, 2], vec![1, 3], vec![1, 4], vec![2, 3], vec![2, 4], vec![3, 4]]);
    }
}