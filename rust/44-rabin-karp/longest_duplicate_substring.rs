//! Longest Duplicate Substring
//! Difficulty: Hard
//!
//! Problem: Find the longest substring that appears at least twice in s. Use rolling hash + binary search on length.
//!
//! Example 1:
//!   Input:  s = "banana"...
//!   Output: "ana"
//!

pub fn longest_duplicate_substring() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "banana";
        let result = longest_duplicate_substring(s);
        assert_eq!(result, "ana");
    }
    #[test]
    fn test_2() {
        let s = "banana";
        let result = longest_duplicate_substring(s);
        assert_eq!(result, "ana");
    }
}