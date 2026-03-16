//! Asteroid Collision
//! Difficulty: Medium
//!
//! Problem: Given asteroids in a row (positive = right, negative = left, absolute value = size), find the state after all collisions. When two meet, the smaller explodes; equal size both explode.
//!
//! Example 1:
//!   Input:  asteroids = [5, 10, -5]...
//!   Output: [5, 10]
//!
//! Example 2:
//!   Input:  asteroids = [8, -8]...
//!   Output: []
//!
//! Time: O(n), Space: O(n)
//!

pub fn asteroid_collision() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let asteroids = vec![5, 10, -5];
        let result = asteroid_collision(asteroids);
        assert_eq!(result, vec![5, 10]);
    }
    #[test]
    fn test_2() {
        let asteroids = vec![8, -8];
        let result = asteroid_collision(asteroids);
        assert_eq!(result, vec![]);
    }
    #[test]
    fn test_3() {
        let asteroids = vec![5, 10, -5];
        let result = asteroid_collision(asteroids);
        assert_eq!(result, vec![5, 10]);
    }
    #[test]
    fn test_edge_1() {
        let asteroids = vec![8, -8];
        let result = asteroid_collision(asteroids);
        assert_eq!(result, vec![]);
    }
}