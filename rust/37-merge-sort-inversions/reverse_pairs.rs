//! Reverse Pairs
//! Difficulty: Hard
//!
//! Problem: Return the number of reverse pairs where i < j and nums[i] > 2 × nums[j].
//!
//! Example 1:
//!   Input:  nums = [1, 3, 2, 3, 1]...
//!   Output: 2
//!

pub fn reverse_pairs(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 3, 2, 3, 1];
        let result = reverse_pairs(nums);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let nums = vec![2, 4, 3, 5, 1];
        let result = reverse_pairs(nums);
        assert_eq!(result, 3);
    }
}