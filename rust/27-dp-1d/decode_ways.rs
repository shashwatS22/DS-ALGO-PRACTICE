//! Decode Ways
//! Difficulty: Medium
//!
//! Problem: A → 1, B → 2, ..., Z → 26. Given a string of digits, return the number of ways to decode it.
//!
//! Example 1:
//!   Input:  s = "226"...
//!   Output: 3
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: "BZ"=226, "VF"=226, "BBF"=2+2+6. Three ways.
//!

pub fn decode_ways() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "226";
        let result = decode_ways(s);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let s = "226";
        let result = decode_ways(s);
        assert_eq!(result, 3);
    }
}