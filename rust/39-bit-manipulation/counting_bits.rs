//! Counting Bits
//! Difficulty: Easy
//!
//! Problem: Return an array ans of length n+1 where ans[i] = number of 1 bits in i.
//!
//! Example 1:
//!   Input:  n = 5...
//!   Output: [0, 1, 1, 2, 1, 2]
//!
//! Time: O(n), Space: O(1)
//!

pub fn counting_bits() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 5;
        let result = counting_bits(n);
        assert_eq!(result, vec![0, 1, 1, 2, 1, 2]);
    }
    #[test]
    fn test_2() {
        let n = 5;
        let result = counting_bits(n);
        assert_eq!(result, vec![0, 1, 1, 2, 1, 2]);
    }
}