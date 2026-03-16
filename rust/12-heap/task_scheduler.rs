//! Task Scheduler
//! Difficulty: Medium
//!
//! Problem: Given tasks (letters) and n (cooldown between same tasks), return the minimum intervals needed to execute all tasks.
//!
//! Example 1:
//!   Input:  tasks = ["A","A","A","B","B","B"] n = 2...
//!   Output: 8
//!
//! Time: O(n), Space: O(1)
//!
//! Explanation: A→B→idle→A→B→idle→A→B.
//!

pub fn task_scheduler() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let tasks = vec!['A', 'A', 'A', 'B', 'B', 'B'];
        let n = 2;
        let result = task_scheduler(tasks, n);
        assert_eq!(result, 8);
    }
    #[test]
    fn test_2() {
        let tasks = vec!['A', 'A', 'A', 'B', 'B', 'B'];
        let n = 2;
        let result = task_scheduler(tasks, n);
        assert_eq!(result, 8);
    }
}