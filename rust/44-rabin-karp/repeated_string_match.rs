//! Repeated String Match
//! Difficulty: Medium
//!
//! Problem: Return the minimum number of times you must repeat string a so that string b is a substring. Return -1 if impossible.
//!
//! Example 1:
//!   Input:  a = "abcd" b = "cdabcdab"...
//!   Output: 3
//!

pub fn repeated_string_match() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let a = "abcd";
        let b = "cdabcdab";
        let result = repeated_string_match(a, b);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let a = "abcd";
        let b = "cdabcdab";
        let result = repeated_string_match(a, b);
        assert_eq!(result, 3);
    }
}