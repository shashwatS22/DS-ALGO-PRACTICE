//! Coin Change II
//! Difficulty: Medium
//!
//! Problem: Return the number of combinations that make up the amount (unlimited coin supply).
//!
//! Example 1:
//!   Input:  amount = 5 coins = [1, 2, 5]...
//!   Output: 4
//!
//! Time: O(amount × n), Space: O(amount)
//!
//! Explanation: 5, 2+2+1, 2+1+1+1, 1+1+1+1+1.
//!

pub fn coin_change_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let amount = 5;
        let coins = vec![1, 2, 5];
        let result = coin_change_ii(amount, coins);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let amount = 5;
        let coins = vec![1, 2, 5];
        let result = coin_change_ii(amount, coins);
        assert_eq!(result, 4);
    }
}