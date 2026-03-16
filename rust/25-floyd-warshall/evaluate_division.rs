//! Evaluate Division
//! Difficulty: Medium
//!
//! Problem: Given equations like A/B = k and queries, compute each query's value. Return -1 if not computable.
//!
//! Example 1:
//!   Input:  equations=[["a","b"],["b","c"]] values=[2.0,3.0] queries=[["a","c"],["...
//!   Output: [6.0, 0.5, -1.0, 1.0, -1.0]
//!

pub fn evaluate_division() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let equations = vec![['a', 'b'], ['b', 'c']];
        let values = vec![2.0, 3.0];
        let queries = vec![['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a'], ['x', 'x']];
        let result = evaluate_division(equations, values, queries);
        assert_eq!(result, vec![6.0, 0.5, -1.0, 1.0, -1.0]);
    }
    #[test]
    fn test_2() {
        let equations = vec![['a', 'b'], ['b', 'c']];
        let values = vec![2.0, 3.0];
        let queries = vec![['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a'], ['x', 'x']];
        let result = evaluate_division(equations, values, queries);
        assert_eq!(result, vec![6.0, 0.5, -1.0, 1.0, -1.0]);
    }
}