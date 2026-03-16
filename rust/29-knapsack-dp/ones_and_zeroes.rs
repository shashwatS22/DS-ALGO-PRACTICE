//! Ones and Zeroes
//! Difficulty: Medium
//!
//! Problem: Given binary strings and limits m (max 0s) and n (max 1s), find the largest subset within both limits.
//!
//! Example 1:
//!   Input:  strs = ["10","0001","111001","1","0"] m = 5, n = 3...
//!   Output: 4
//!

pub fn ones_and_zeroes() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let strs = vec!['10', '0001', '111001', '1', '0'];
        let m = 5;
        let n = 3;
        let result = ones_and_zeroes(strs, m, n);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let strs = vec!['10', '0001', '111001', '1', '0'];
        let m = 5;
        let n = 3;
        let result = ones_and_zeroes(strs, m, n);
        assert_eq!(result, 4);
    }
}