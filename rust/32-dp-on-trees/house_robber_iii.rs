//! House Robber III
//! Difficulty: Medium
//!
//! Problem: Rob houses arranged in a binary tree. You cannot rob two directly linked nodes. Return the maximum amount.
//!
//! Example 1:
//!   Input:  root = [3,2,3,null,3,null,1]...
//!   Output: 7
//!
//! Explanation: Rob nodes 3 (root), 3 (left-right), 1 (right-right): 3+3+1=7.
//!

pub fn house_robber_iii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3,2,3,null,3,null,1];
        let result = house_robber_iii(root);
        assert_eq!(result, 7);
    }
    #[test]
    fn test_2() {
        let root = [3,2,3,null,3,null,1];
        let result = house_robber_iii(root);
        assert_eq!(result, 7);
    }
}