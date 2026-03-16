//! Strange Printer
//! Difficulty: Hard
//!
//! Problem: A printer can print a sequence of the same character each turn, overwriting the previous characters. Return the minimum number of turns to print the string.
//!
//! Example 1:
//!   Input:  s = "aaabbb"...
//!   Output: 2
//!
//! Example 2:
//!   Input:  s = "aba"...
//!   Output: 2
//!

pub fn strange_printer() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let s = "aaabbb";
        let result = strange_printer(s);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let s = "aba";
        let result = strange_printer(s);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_3() {
        let s = "aaabbb";
        let result = strange_printer(s);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_edge_1() {
        let s = "aba";
        let result = strange_printer(s);
        assert_eq!(result, 2);
    }
}