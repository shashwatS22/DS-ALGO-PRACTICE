//! Interleaving String
//! Difficulty: Hard
//!
//! Problem: Given strings s1, s2, s3, return true if s3 is formed by interleaving s1 and s2.
//!
//! Example 1:
//!   Input:  s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"...
//!   Output: true
//!

pub fn interleaving_string() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s1 = "aabcc";
        let s2 = "dbbca";
        let s3 = "aadbbcbcac";
        let result = interleaving_string(s1, s2, s3);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let s1 = "aabcc";
        let s2 = "dbbca";
        let s3 = "aadbbcbcac";
        let result = interleaving_string(s1, s2, s3);
        assert_eq!(result, true);
    }
}