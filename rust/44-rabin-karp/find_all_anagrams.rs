//! Find All Anagrams in a String
//! Difficulty: Medium
//!
//! Problem: Return all start indices of anagrams of pattern p in string s.
//!
//! Example 1:
//!   Input:  s = "cbaebabacd" p = "abc"...
//!   Output: [0, 6]
//!
//! Time: O(n), Space: O(1)
//!

pub fn find_all_anagrams() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "cbaebabacd";
        let p = "abc";
        let result = find_all_anagrams(s, p);
        assert_eq!(result, vec![0, 6]);
    }
    #[test]
    fn test_2() {
        let s = "cbaebabacd";
        let p = "abc";
        let result = find_all_anagrams(s, p);
        assert_eq!(result, vec![0, 6]);
    }
}