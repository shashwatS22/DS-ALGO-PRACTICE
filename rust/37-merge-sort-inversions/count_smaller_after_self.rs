//! Count of Smaller Numbers After Self
//! Difficulty: Hard
//!
//! Problem: For each element, count how many numbers to its right are smaller.
//!
//! Example 1:
//!   Input:  nums = [5, 2, 6, 1]...
//!   Output: [2, 1, 1, 0]
//!

pub fn count_smaller_after_self(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![5, 2, 6, 1];
        let result = count_smaller_after_self(nums);
        assert_eq!(result, vec![2, 1, 1, 0]);
    }
    #[test]
    fn test_2() {
        let nums = vec![5, 2, 6, 1];
        let result = count_smaller_after_self(nums);
        assert_eq!(result, vec![2, 1, 1, 0]);
    }
}