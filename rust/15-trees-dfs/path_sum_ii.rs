//! Path Sum II
//! Difficulty: Medium
//!
//! Problem: Find all root-to-leaf paths where the sum equals targetSum.
//!
//! Example 1:
//!   Input:  root = [5,4,8,11,null,13,4,7,2,null,null,5,1] targetSum = 22...
//!   Output: [[5,4,11,2],[5,8,4,5]]
//!

pub fn path_sum_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [5,4,8,11,null,13,4,7,2,null,null,5,1];
        let targetSum = 22;
        let result = path_sum_ii(root, targetSum);
        assert_eq!(result, vec!vec![vec![5, 4, 11, 2], vec![5, 8, 4, 5]]);
    }
    #[test]
    fn test_2() {
        let root = [5,4,8,11,null,13,4,7,2,null,null,5,1];
        let targetSum = 22;
        let result = path_sum_ii(root, targetSum);
        assert_eq!(result, vec!vec![vec![5, 4, 11, 2], vec![5, 8, 4, 5]]);
    }
}