//! Optimize Water Distribution
//! Difficulty: Hard
//!
//! Problem: n houses. Wells[i] = cost to build well at house i. Pipes[i] = [house1, house2, cost] to lay pipe. Connect all houses to water at minimum cost. (Add virtual node 0 for wells.)
//!
//! Example 1:
//!   Input:  n=3, wells=[1,2,2], pipes=[[1,2,1],[2,3,1]]...
//!   Output: 3
//!
//! Time: O(E log E), Space: O(V)
//!

pub fn optimize_water_distribution() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 3;
        let wells = vec![1, 2, 2];
        let pipes = vec![[1, 2, 1], [2, 3, 1]];
        let result = optimize_water_distribution(n, wells, pipes);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let n = 3;
        let wells = vec![1, 2, 2];
        let pipes = vec![[1, 2, 1], [2, 3, 1]];
        let result = optimize_water_distribution(n, wells, pipes);
        assert_eq!(result, 3);
    }
}