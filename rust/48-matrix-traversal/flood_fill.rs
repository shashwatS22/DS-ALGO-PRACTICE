//! Flood Fill
//! Difficulty: Easy
//!
//! Problem: Starting at (sr, sc), perform a flood fill — change all connected cells with the same color to newColor.
//!
//! Example 1:
//!   Input:  image = [[1,1,1],[1,1,0],[1,0,1]] sr = 1, sc = 1, newColor = 2...
//!   Output: [[2,2,2],[2,2,0],[2,0,1]]
//!
//! Time: O(mn), Space: O(mn)
//!

pub fn flood_fill() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let image = vec![[1, 1, 1], [1, 1, 0], [1, 0, 1]];
        let sr = 1;
        let sc = 1;
        let newColor = 2;
        let result = flood_fill(image, sr, sc, newColor);
        assert_eq!(result, vec!vec![vec![2, 2, 2], vec![2, 2, 0], vec![2, 0, 1]]);
    }
    #[test]
    fn test_2() {
        let image = vec![[1, 1, 1], [1, 1, 0], [1, 0, 1]];
        let sr = 1;
        let sc = 1;
        let newColor = 2;
        let result = flood_fill(image, sr, sc, newColor);
        assert_eq!(result, vec!vec![vec![2, 2, 2], vec![2, 2, 0], vec![2, 0, 1]]);
    }
}