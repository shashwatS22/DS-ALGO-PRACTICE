//! Fruit Into Baskets
//! Difficulty: Medium
//!
//! Problem: Given a row of fruit trees where fruits[i] is the type of fruit on tree i, you have two baskets and can pick one fruit per tree. You must pick a contiguous section and each basket holds only one type. Return the maximum fruits you can pick.
//!
//! Example 1:
//!   Input:  fruits = [1, 2, 1, 2, 3]...
//!   Output: 4
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: Pick indices 0–3: [1,2,1,2], two types.
//!

pub fn fruit_into_baskets() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let fruits = vec![1, 2, 1, 2, 3];
        let result = fruit_into_baskets(fruits);
        assert_eq!(result, 4);
    }
    #[test]
    fn test_2() {
        let fruits = vec![1];
        let result = fruit_into_baskets(fruits);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_3() {
        let fruits = vec![1, 1, 1];
        let result = fruit_into_baskets(fruits);
        assert_eq!(result, 3);
    }
}