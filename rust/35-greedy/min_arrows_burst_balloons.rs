//! Minimum Number of Arrows to Burst Balloons
//! Difficulty: Medium
//!
//! Problem: Balloons are horizontal at y-axis. An arrow shot vertically at x bursts all balloons whose [xstart, xend] spans x. Return minimum arrows.
//!
//! Example 1:
//!   Input:  points = [[10,16],[2,8],[1,6],[7,12]]...
//!   Output: 2
//!

pub fn min_arrows_burst_balloons() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let points = vec![[10, 16], [2, 8], [1, 6], [7, 12]];
        let result = min_arrows_burst_balloons(points);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let points = vec![[10, 16], [2, 8], [1, 6], [7, 12]];
        let result = min_arrows_burst_balloons(points);
        assert_eq!(result, 2);
    }
}