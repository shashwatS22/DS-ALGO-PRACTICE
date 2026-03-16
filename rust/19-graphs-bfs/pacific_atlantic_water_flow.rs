//! Pacific Atlantic Water Flow
//! Difficulty: Medium
//!
//! Problem: Water can flow to adjacent cells with equal or lower height. Find all cells from which water can flow to both the Pacific (top/left) and Atlantic (bottom/right) oceans.
//!
//! Example 1:
//!   Input:  heights = [   [1,2,2,3,5],   [3,2,3,4,4],   [2,4,5,3,1],   [6,7,1,4,5]...
//!   Output: [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn pacific_atlantic_water_flow(heights: Vec<Vec<i32>>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let heights = [;
        let result = pacific_atlantic_water_flow(heights);
        assert_eq!(result, vec!vec![vec![0, 4], vec![1, 3], vec![1, 4], vec![2, 2], vec![3, 0], vec![3, 1], vec![4, 0]]);
    }
    #[test]
    fn test_2() {
        let heights = [;
        let result = pacific_atlantic_water_flow(heights);
        assert_eq!(result, vec!vec![vec![0, 4], vec![1, 3], vec![1, 4], vec![2, 2], vec![3, 0], vec![3, 1], vec![4, 0]]);
    }
}