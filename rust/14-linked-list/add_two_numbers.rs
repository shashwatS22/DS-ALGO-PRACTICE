//! Add Two Numbers
//! Difficulty: Medium
//!
//! Problem: Two non-empty linked lists represent two non-negative integers (digits in reverse order). Add and return the sum as a linked list.
//!
//! Example 1:
//!   Input:  l1 = [2, 4, 3]   (represents 342) l2 = [5, 6, 4]   (represents 465)...
//!   Output: [7, 0, 8]         (represents 807)
//!
//! Time: O(max(m,n)), Space: O(1)
//!

pub fn add_two_numbers() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let l1 = [2, 4, 3]   (represents 342);
        let l2 = [5, 6, 4]   (represents 465);
        let result = add_two_numbers(l1, l2);
        assert_eq!(result, '[7, 0, 8]         (represents 807)');
    }
    #[test]
    fn test_2() {
        let l1 = [2, 4, 3]   (represents 342);
        let l2 = [5, 6, 4]   (represents 465);
        let result = add_two_numbers(l1, l2);
        assert_eq!(result, '[7, 0, 8]         (represents 807)');
    }
}