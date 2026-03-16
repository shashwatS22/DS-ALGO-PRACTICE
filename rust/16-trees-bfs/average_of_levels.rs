//! Average of Levels in Binary Tree
//! Difficulty: Easy
//!
//! Problem: Given the root, return the average value of nodes at each level.
//!
//! Example 1:
//!   Input:  root = [3, 9, 20, null, null, 15, 7]...
//!   Output: [3.0, 14.5, 11.0]
//!

pub fn average_of_levels() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = average_of_levels(root);
        assert_eq!(result, vec![3.0, 14.5, 11.0]);
    }
    #[test]
    fn test_2() {
        let root = [3, 9, 20, null, null, 15, 7];
        let result = average_of_levels(root);
        assert_eq!(result, vec![3.0, 14.5, 11.0]);
    }
}