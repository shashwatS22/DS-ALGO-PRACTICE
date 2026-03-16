//! Coin Change
//! Difficulty: Medium
//!
//! Problem: Given coin denominations and an amount, return the fewest number of coins to make that amount. Return -1 if impossible.
//!
//! Example 1:
//!   Input:  coins = [1, 5, 11] amount = 15...
//!   Output: 3
//!
//! Time: O(amount × n), Space: O(amount)
//!
//! Explanation: 11+1+1+1=4 coins? No: 5+5+5=3 coins.
//!

pub fn coin_change() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let coins = vec![1, 5, 11];
        let amount = 15;
        let result = coin_change(coins, amount);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let coins = vec![1, 5, 11];
        let amount = 15;
        let result = coin_change(coins, amount);
        assert_eq!(result, 3);
    }
}