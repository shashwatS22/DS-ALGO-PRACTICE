//! Walls and Gates
//! Difficulty: Medium
//!
//! Problem: Fill each empty room (INF) with the distance to its nearest gate (0). Walls are -1. Multi-source BFS from all gates simultaneously.
//!
//! Example 1:
//!   Input:  rooms = [   [INF, -1,   0, INF],   [INF, INF, INF,  -1],   [INF,  -1, ...
//!   Output: [   [3,  -1,  0,  1],   [2,   2,  1, -1],   [1,  -1,  2, -1],   [0,  -
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn walls_and_gates() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let rooms = [;
        let result = walls_and_gates(rooms);
        assert_eq!(result, vec!vec![vec![3, -1, 0, 1], vec![2, 2, 1, -1], vec![1, -1, 2, -1], vec![0, -1, 3, 4]]);
    }
    #[test]
    fn test_2() {
        let rooms = [;
        let result = walls_and_gates(rooms);
        assert_eq!(result, vec!vec![vec![3, -1, 0, 1], vec![2, 2, 1, -1], vec![1, -1, 2, -1], vec![0, -1, 3, 4]]);
    }
}