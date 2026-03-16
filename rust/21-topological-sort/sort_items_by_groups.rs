//! Sort Items by Groups Respecting Dependencies
//! Difficulty: Hard
//!
//! Problem: n items belong to groups. Some items must come before others. Return a valid ordering respecting both item and group dependencies, or [] if impossible.
//!
//! Example 1:
//!   Input:  n=8, m=2 group=[-1,-1,1,0,0,1,0,-1] beforeItems=[[],[6],[5],[6],[3,6],...
//!   Output: [6,3,4,1,5,2,0,7]  (one valid answer)
//!

pub fn sort_items_by_groups() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 8;
        let m = 2;
        let group = vec![-1, -1, 1, 0, 0, 1, 0, -1];
        let beforeItems = vec![[], [6], [5], [6], [3, 6], [], [], []];
        let result = sort_items_by_groups(n, m, group, beforeItems);
        assert_eq!(result, '[6,3,4,1,5,2,0,7]  (one valid answer)');
    }
    #[test]
    fn test_2() {
        let n = 8;
        let m = 2;
        let group = vec![-1, -1, 1, 0, 0, 1, 0, -1];
        let beforeItems = vec![[], [6], [5], [6], [3, 6], [], [], []];
        let result = sort_items_by_groups(n, m, group, beforeItems);
        assert_eq!(result, '[6,3,4,1,5,2,0,7]  (one valid answer)');
    }
}