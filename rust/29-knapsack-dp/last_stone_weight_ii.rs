//! Last Stone Weight II
//! Difficulty: Medium
//!
//! Problem: Split stones into two groups; smash them together. Minimize the resulting total. (Same as minimize the absolute difference of two subsets.)
//!
//! Example 1:
//!   Input:  stones = [2, 7, 4, 1, 8, 1]...
//!   Output: 1
//!

pub fn last_stone_weight_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let stones = vec![2, 7, 4, 1, 8, 1];
        let result = last_stone_weight_ii(stones);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_2() {
        let stones = vec![2, 7, 4, 1, 8, 1];
        let result = last_stone_weight_ii(stones);
        assert_eq!(result, 1);
    }
}