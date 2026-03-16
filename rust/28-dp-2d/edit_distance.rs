//! Edit Distance
//! Difficulty: Hard
//!
//! Problem: Given two strings, return the minimum operations (insert, delete, replace) to convert word1 to word2.
//!
//! Example 1:
//!   Input:  word1 = "horse" word2 = "ros"...
//!   Output: 3
//!
//! Time: O(mn), Space: O(mn)
//!
//! Explanation: horse→rorse(replace h→r)→rose(remove r)→ros(remove e).
//!

pub fn edit_distance() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let word1 = "horse";
        let word2 = "ros";
        let result = edit_distance(word1, word2);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let word1 = "horse";
        let word2 = "ros";
        let result = edit_distance(word1, word2);
        assert_eq!(result, 3);
    }
}