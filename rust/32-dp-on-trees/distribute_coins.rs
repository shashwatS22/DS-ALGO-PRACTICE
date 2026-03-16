//! Distribute Coins in Binary Tree
//! Difficulty: Medium
//!
//! Problem: Each node has some coins; total coins == n nodes. Each move transfers one coin to an adjacent node. Return minimum number of moves.
//!
//! Example 1:
//!   Input:  root = [3,0,0]...
//!   Output: 2
//!

pub fn distribute_coins() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = vec![3, 0, 0];
        let result = distribute_coins(root);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let root = vec![3, 0, 0];
        let result = distribute_coins(root);
        assert_eq!(result, 2);
    }
}