//! Evaluate Reverse Polish Notation
//! Difficulty: Medium
//!
//! Problem: Evaluate the value of an arithmetic expression in Reverse Polish Notation (postfix).
//!
//! Example 1:
//!   Input:  tokens = ["2","1","+","3","*"]...
//!   Output: 9
//!
//! Example 2:
//!   Input:  tokens = ["4","13","5","/","+"]...
//!   Output: 6
//!
//! Time: O(n), Space: O(n)
//!
//! Explanation: ((2 + 1) * 3) = 9
//!

pub fn eval_rpn() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let tokens = vec!['2', '1', '+', '3', '*'];
        let result = eval_rpn(tokens);
        assert_eq!(result, 9);
    }
    #[test]
    fn test_2() {
        let tokens = vec!['4', '13', '5', '/', '+'];
        let result = eval_rpn(tokens);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_3() {
        let tokens = vec!['2', '1', '+', '3', '*'];
        let result = eval_rpn(tokens);
        assert_eq!(result, 9);
    }
    #[test]
    fn test_edge_1() {
        let tokens = vec!['4', '13', '5', '/', '+'];
        let result = eval_rpn(tokens);
        assert_eq!(result, 6);
    }
}