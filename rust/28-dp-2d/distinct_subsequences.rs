//! Distinct Subsequences
//! Difficulty: Hard
//!
//! Problem: Return the number of distinct subsequences of s that equal t.
//!
//! Example 1:
//!   Input:  s = "rabbbit" t = "rabbit"...
//!   Output: 3
//!

pub fn distinct_subsequences() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "rabbbit";
        let t = "rabbit";
        let result = distinct_subsequences(s, t);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let s = "rabbbit";
        let t = "rabbit";
        let result = distinct_subsequences(s, t);
        assert_eq!(result, 3);
    }
}