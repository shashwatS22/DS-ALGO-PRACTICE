//! Koko Eating Bananas
//! Difficulty: Medium
//!
//! Problem: Koko has n piles of bananas. She has h hours to eat all of them. Each hour she eats at most k bananas from one pile. Find the minimum integer k.
//!
//! Example 1:
//!   Input:  piles = [3, 6, 7, 11] h = 8...
//!   Output: 4
//!
//! Time: O(n log range), Space: O(1)
//!

pub fn koko_eating_bananas() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let piles = vec![3, 6, 7, 11];
        let h = 8;
        let result = koko_eating_bananas(piles, h);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let piles = vec![1];
        let h = 1;
        let result = koko_eating_bananas(piles, h);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let piles = vec![3, 6, 7, 11];
        let h = 4;
        let result = koko_eating_bananas(piles, h);
        assert_eq!(result, 11);
    }
}