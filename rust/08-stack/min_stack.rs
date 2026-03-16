//! Min Stack
//! Difficulty: Easy
//!
//! Problem: Design a stack that supports push, pop, top, and getMin in O(1).
//!
//! Example 1:
//!   Input:  ["MinStack","push","push","push","getMin","pop","top","getMin"] [[], [...
//!   Output: [null, null, null, null, -3, null, 0, -2]
//!
//! Time: O(1) per op, Space: O(n)
//!

pub fn min_stack() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = min_stack();
        assert_eq!(result, '[null, null, null, null, -3, null, 0, -2]');
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = min_stack(n);
        assert_eq!(result, 0);
    }
}