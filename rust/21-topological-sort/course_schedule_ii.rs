//! Course Schedule II
//! Difficulty: Medium
//!
//! Problem: Return the ordering of courses to finish all courses given prerequisites. Return empty array if impossible.
//!
//! Example 1:
//!   Input:  numCourses = 4 prerequisites = [[1,0],[2,0],[3,1],[3,2]]...
//!   Output: [0, 1, 2, 3]  (or [0, 2, 1, 3])
//!
//! Time: O(V+E), Space: O(V)
//!

pub fn course_schedule_ii() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let numCourses = 4;
        let prerequisites = vec![[1, 0], [2, 0], [3, 1], [3, 2]];
        let result = course_schedule_ii(numCourses, prerequisites);
        assert_eq!(result, '[0, 1, 2, 3]  (or [0, 2, 1, 3])');
    }
    #[test]
    fn test_2() {
        let numCourses = 4;
        let prerequisites = vec![[1, 0], [2, 0], [3, 1], [3, 2]];
        let result = course_schedule_ii(numCourses, prerequisites);
        assert_eq!(result, '[0, 1, 2, 3]  (or [0, 2, 1, 3])');
    }
}