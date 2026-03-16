//! Profitable Schemes
//! Difficulty: Hard
//!
//! Problem: n members, at most minProfit profit needed. Each crime requires members and gives profit. Count schemes with at least minProfit total profit. Return mod 10^9+7.
//!
//! Example 1:
//!   Input:  n=5, minProfit=3 group=[2,2], profit=[2,3]...
//!   Output: 2
//!

pub fn profitable_schemes() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 5;
        let minProfit = 3;
        let group = vec![2, 2];
        let profit = vec![2, 3];
        let result = profitable_schemes(n, minProfit, group, profit);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let n = 5;
        let minProfit = 3;
        let group = vec![2, 2];
        let profit = vec![2, 3];
        let result = profitable_schemes(n, minProfit, group, profit);
        assert_eq!(result, 2);
    }
}