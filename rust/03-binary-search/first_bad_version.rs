//! First Bad Version
//! Difficulty: Easy
//!
//! Problem: You have n versions [1..n]. Once a version is bad, all subsequent versions are bad. Given an API isBadVersion(version), find the first bad version using minimum calls.
//!
//! Example 1:
//!   Input:  n = 5, bad = 4...
//!   Output: 4
//!
//! Time: O(log n), Space: O(1)
//!

pub fn first_bad_version() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 5;
        let bad = 4;
        let result = first_bad_version(n, bad);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let n = 5;
        let bad = 4;
        let result = first_bad_version(n, bad);
        assert_eq!(result, 4);
    }
}