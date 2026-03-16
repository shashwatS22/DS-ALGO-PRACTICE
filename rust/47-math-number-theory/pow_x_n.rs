//! Pow(x, n)
//! Difficulty: Medium
//!
//! Problem: Implement pow(x, n) which calculates x^n, including negative n.
//!
//! Example 1:
//!   Input:  x = 2.0, n = 10...
//!   Output: 1024.0
//!
//! Example 2:
//!   Input:  x = 2.1, n = 3...
//!   Output: 9.261
//!
//! Time: O(log n), Space: O(log n)
//!

pub fn pow_x_n() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let x = 2.0;
        let n = 10;
        let result = pow_x_n(x, n);
        assert_eq!(result, 1024.0);
    }
    #[test]
    fn test_2() {
        let x = 2.1;
        let n = 3;
        let result = pow_x_n(x, n);
        assert_eq!(result, 9.261);
    }
    #[test]
    fn test_3() {
        let x = 2.0;
        let n = 10;
        let result = pow_x_n(x, n);
        assert_eq!(result, 1024.0);
    }
    #[test]
    fn test_edge_1() {
        let x = 2.1;
        let n = 3;
        let result = pow_x_n(x, n);
        assert_eq!(result, 9.261);
    }
}