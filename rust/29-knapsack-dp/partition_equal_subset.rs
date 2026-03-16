//! Partition Equal Subset Sum
//! Difficulty: Medium
//!
//! Problem: Return true if the array can be partitioned into two subsets with equal sums.
//!
//! Example 1:
//!   Input:  nums = [1, 5, 11, 5]...
//!   Output: true
//!
//! Time: O(n × sum), Space: O(sum)
//!
//! Explanation: [1,5,5] and [11].
//!

pub fn partition_equal_subset(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 5, 11, 5];
        let result = partition_equal_subset(nums);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 5, 11, 5];
        let result = partition_equal_subset(nums);
        assert_eq!(result, true);
    }
}