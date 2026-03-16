//! Distribute Repeating Integers
//! Difficulty: Hard
//!
//! Problem: n customers each need quantity[i] units. m types of supply with cnt[i] units each. Assign each customer one supply type. Return true if all customers can be satisfied.
//!
//! Example 1:
//!   Input:  nums = [1,2,3,4] quantity = [2]...
//!   Output: false
//!

pub fn distribute_repeating_integers(nums: Vec<i32>) -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let nums = vec![1, 2, 3, 4];
        let quantity = vec![2];
        let result = distribute_repeating_integers(nums, quantity);
        assert_eq!(result, false);
    }
    #[test]
    fn test_2() {
        let nums = vec![1, 2, 3, 4];
        let quantity = vec![2];
        let result = distribute_repeating_integers(nums, quantity);
        assert_eq!(result, false);
    }
}