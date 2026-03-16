//! Find First Occurrence in String
//! Difficulty: Easy
//!
//! Problem: Return the index of the first occurrence of needle in haystack, or -1 if absent. Solve in O(n+m).
//!
//! Example 1:
//!   Input:  haystack = "sadbutsad" needle = "sad"...
//!   Output: 0
//!
//! Time: O(n+m), Space: O(m)
//!

pub fn str_str() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let haystack = "sadbutsad";
        let needle = "sad";
        let result = str_str(haystack, needle);
        assert_eq!(result, 0);
    }
    #[test]
    fn test_2() {
        let haystack = "sadbutsad";
        let needle = "sad";
        let result = str_str(haystack, needle);
        assert_eq!(result, 0);
    }
}