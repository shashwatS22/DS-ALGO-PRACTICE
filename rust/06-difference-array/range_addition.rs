//! Range Addition
//! Difficulty: Medium
//!
//! Problem: Given length n and a list of operations [startIndex, endIndex, inc], apply all increments and return the final array.
//!
//! Example 1:
//!   Input:  n = 5 updates = [[1,3,2],[2,4,3],[0,2,-2]]...
//!   Output: [-2, 0, 3, 5, 3]
//!
//! Time: O(m+n), Space: O(n)
//!

pub fn range_addition() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 5;
        let updates = vec![[1, 3, 2], [2, 4, 3], [0, 2, -2]];
        let result = range_addition(n, updates);
        assert_eq!(result, vec![-2, 0, 3, 5, 3]);
    }
    #[test]
    fn test_2() {
        let n = 5;
        let updates = vec![[1, 3, 2], [2, 4, 3], [0, 2, -2]];
        let result = range_addition(n, updates);
        assert_eq!(result, vec![-2, 0, 3, 5, 3]);
    }
}