//! Rotate Image
//! Difficulty: Medium
//!
//! Problem: Rotate an n×n matrix 90 degrees clockwise in-place.
//!
//! Example 1:
//!   Input:  matrix = [[1,2,3],[4,5,6],[7,8,9]]...
//!   Output: [[7,4,1],[8,5,2],[9,6,3]]
//!
//! Time: O(n²), Space: O(1)
//!

pub fn rotate_image() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let matrix = vec![[1, 2, 3], [4, 5, 6], [7, 8, 9]];
        let result = rotate_image(matrix);
        assert_eq!(result, vec!vec![vec![7, 4, 1], vec![8, 5, 2], vec![9, 6, 3]]);
    }
    #[test]
    fn test_2() {
        let matrix = vec![[1, 2, 3], [4, 5, 6], [7, 8, 9]];
        let result = rotate_image(matrix);
        assert_eq!(result, vec!vec![vec![7, 4, 1], vec![8, 5, 2], vec![9, 6, 3]]);
    }
}