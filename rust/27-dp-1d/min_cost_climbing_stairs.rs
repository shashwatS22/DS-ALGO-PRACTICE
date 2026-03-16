//! Min Cost Climbing Stairs
//! Difficulty: Easy
//!
//! Problem: Given cost[i] to step on stair i, you can start at step 0 or 1, and climb 1 or 2 steps. Find minimum cost to reach the top.
//!
//! Example 1:
//!   Input:  cost = [10, 15, 20]...
//!   Output: 15
//!
//! Time: O(n), Space: O(1)
//!

pub fn min_cost_climbing_stairs() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let cost = vec![10, 15, 20];
        let result = min_cost_climbing_stairs(cost);
        assert_eq!(result, 15);
    }
    #[test]
    fn test_2() {
        let cost = vec![10, 15, 20];
        let result = min_cost_climbing_stairs(cost);
        assert_eq!(result, 15);
    }
}