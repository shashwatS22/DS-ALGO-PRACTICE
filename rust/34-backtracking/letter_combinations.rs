//! Letter Combinations of Phone Number
//! Difficulty: Medium
//!
//! Problem: Given a string of digits (2–9), return all possible letter combinations they could represent (phone keypad mapping).
//!
//! Example 1:
//!   Input:  digits = "23"...
//!   Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
//!
//! Time: O(4ⁿ), Space: O(n)
//!

pub fn letter_combinations() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let digits = "23";
        let result = letter_combinations(digits);
        assert_eq!(result, vec!['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']);
    }
    #[test]
    fn test_2() {
        let digits = "23";
        let result = letter_combinations(digits);
        assert_eq!(result, vec!['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']);
    }
}