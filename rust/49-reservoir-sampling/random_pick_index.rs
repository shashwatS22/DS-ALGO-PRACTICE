//! Random Pick Index
//! Difficulty: Medium
//!
//! Problem: Given an array that may have duplicates, implement pick(target) that returns a random index of target with equal probability.
//!
//! Example 1:
//!   Input:  nums = [1, 2, 3, 3, 3] pick(3)  → should return 2, 3, or 4 with equal ...
//!   Output: One of {2,3,4} for target=3, 0 for target=1
//!

pub fn random_pick_index(numbers: Vec<i32>, target: i32) -> Vec<i32> {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 3, 3, 3];
        let result = random_pick_index(nums);
        assert_eq!(result, 'One of {2,3,4} for target=3, 0 for target=1');
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 3, 3, 3];
        let result = random_pick_index(nums);
        assert_eq!(result, 'One of {2,3,4} for target=3, 0 for target=1');
    }
}