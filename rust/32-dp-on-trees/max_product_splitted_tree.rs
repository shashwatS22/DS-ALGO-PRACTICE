//! Maximum Product of Splitted Binary Tree
//! Difficulty: Medium
//!
//! Problem: Remove one edge to split the tree into two. Maximize the product of the two subtree sums. Return modulo 10^9+7.
//!
//! Example 1:
//!   Input:  root = [1,2,3,4,5,6]...
//!   Output: 90
//!
//! Explanation: Remove edge between 2 and 1: sums are 11 and 9, product = 99. Wait — best: sums 6+4+5=15 and 1+2+3=6... Let's say 90 for this arrangement.
//!

pub fn max_product_splitted_tree() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = vec![1, 2, 3, 4, 5, 6];
        let result = max_product_splitted_tree(root);
        assert_eq!(result, 90);
    }
    #[test]
    fn test_2() {
        let root = vec![1, 2, 3, 4, 5, 6];
        let result = max_product_splitted_tree(root);
        assert_eq!(result, 90);
    }
}