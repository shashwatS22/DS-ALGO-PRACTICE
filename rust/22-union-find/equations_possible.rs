//! Satisfiability of Equality Equations
//! Difficulty: Medium
//!
//! Problem: Given equations like "a==b" and "a!=b", return true if all equations can be satisfied simultaneously.
//!
//! Example 1:
//!   Input:  equations = ["a==b","b!=a"]...
//!   Output: false
//!
//! Time: O(n), Space: O(n)
//!

pub fn equations_possible() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let equations = vec!['a==b', 'b!=a'];
        let result = equations_possible(equations);
        assert_eq!(result, false);
    }
    #[test]
    fn test_2() {
        let equations = vec!['a==b', 'b!=a'];
        let result = equations_possible(equations);
        assert_eq!(result, false);
    }
}