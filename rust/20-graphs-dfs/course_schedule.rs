//! Course Schedule (Cycle Detection)
//! Difficulty: Medium
//!
//! Problem: There are numCourses courses. Given a list of [course, prerequisite] pairs, return true if it's possible to finish all courses (i.e., no cycle).
//!
//! Example 1:
//!   Input:  numCourses = 2 prerequisites = [[1, 0]]...
//!   Output: true
//!
//! Example 2:
//!   Input:  numCourses = 2 prerequisites = [[1,0],[0,1]]...
//!   Output: false
//!
//! Time: O(V+E), Space: O(V)
//!

pub fn course_schedule() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let numCourses = 2;
        let prerequisites = vec![[1, 0]];
        let result = course_schedule(numCourses, prerequisites);
        assert_eq!(result, true);
    }
    #[test]
    fn test_2() {
        let numCourses = 2;
        let prerequisites = vec![[1, 0], [0, 1]];
        let result = course_schedule(numCourses, prerequisites);
        assert_eq!(result, false);
    }
    #[test]
    fn test_3() {
        let numCourses = 2;
        let prerequisites = vec![[1, 0]];
        let result = course_schedule(numCourses, prerequisites);
        assert_eq!(result, true);
    }
    #[test]
    fn test_edge_1() {
        let numCourses = 2;
        let prerequisites = vec![[1, 0], [0, 1]];
        let result = course_schedule(numCourses, prerequisites);
        assert_eq!(result, false);
    }
}