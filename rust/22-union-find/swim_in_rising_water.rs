//! Swim in Rising Water
//! Difficulty: Hard
//!
//! Problem: In an n×n grid where grid[i][j] is the elevation, rain rises at time t. At time t you can swim to adjacent cells with elevation ≤ t. Find minimum time to swim from top-left to bottom-right.
//!
//! Example 1:
//!   Input:  grid = [[0,2],[1,3]]...
//!   Output: 3
//!
//! Time: O(mn log(mn)), Space: O(mn)
//!

pub fn swim_in_rising_water() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let grid = vec![[0, 2], [1, 3]];
        let result = swim_in_rising_water(grid);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let grid = vec![[0, 2], [1, 3]];
        let result = swim_in_rising_water(grid);
        assert_eq!(result, 3);
    }
}