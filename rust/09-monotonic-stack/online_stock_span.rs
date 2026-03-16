//! Online Stock Span
//! Difficulty: Medium
//!
//! Problem: Design a class that collects daily stock prices. For each day's price, return the span (consecutive days before today where the price was ≤ today's price, including today).
//!
//! Example 1:
//!   Input:  ["StockSpanner","next","next","next","next","next","next","next"] [[],...
//!   Output: [null, 1, 1, 1, 2, 1, 4, 6]
//!
//! Time: O(n), Space: O(n)
//!

pub fn online_stock_span() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = online_stock_span();
        assert_eq!(result, '[null, 1, 1, 1, 2, 1, 4, 6]');
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = online_stock_span(n);
        assert_eq!(result, 0);
    }
}