//! Candy
//! Difficulty: Hard
//!
//! Problem: Children in a row with ratings. Give each child ≥1 candy. Children with higher rating than neighbors get more candy. Find minimum total candies.
//!
//! Example 1:
//!   Input:  ratings = [1, 0, 2]...
//!   Output: 5
//!
//! Explanation: [2,1,2] candies.
//!

pub fn candy() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let ratings = vec![1, 0, 2];
        let result = candy(ratings);
        assert_eq!(result, 5);
    }
    #[test]
    fn test_2() {
        let ratings = vec![1, 0, 2];
        let result = candy(ratings);
        assert_eq!(result, 5);
    }
}