//! Decode String
//! Difficulty: Medium
//!
//! Problem: Given an encoded string where k[encoded_string] means the encoded_string repeated k times, decode it.
//!
//! Example 1:
//!   Input:  s = "3[a]2[bc]"...
//!   Output: "aaabcbc"
//!
//! Example 2:
//!   Input:  s = "3[a2[c]]"...
//!   Output: "accaccacc"
//!
//! Time: O(n), Space: O(n)
//!

pub fn decode_string() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "3[a]2[bc]";
        let result = decode_string(s);
        assert_eq!(result, "aaabcbc");
    }
    #[test]
    fn test_2() {
        let s = "3[a2[c]]";
        let result = decode_string(s);
        assert_eq!(result, "accaccacc");
    }
    #[test]
    fn test_3() {
        let s = "3[a]2[bc]";
        let result = decode_string(s);
        assert_eq!(result, "aaabcbc");
    }
    #[test]
    fn test_edge_1() {
        let s = "3[a2[c]]";
        let result = decode_string(s);
        assert_eq!(result, "accaccacc");
    }
}