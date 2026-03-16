//! Car Pooling
//! Difficulty: Medium
//!
//! Problem: A car with capacity passengers. Given trips [numPassengers, from, to], return true if the car can pick up all passengers without exceeding capacity at any point.
//!
//! Example 1:
//!   Input:  trips = [[2,1,5],[3,3,7]] capacity = 4...
//!   Output: false
//!
//! Example 2:
//!   Input:  trips = [[2,1,5],[3,3,7]] capacity = 5...
//!   Output: true
//!
//! Time: O(n), Space: O(max_pos)
//!

pub fn car_pooling() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let trips = vec![[2, 1, 5], [3, 3, 7]];
        let capacity = 4;
        let result = car_pooling(trips, capacity);
        assert_eq!(result, false);
    }
    #[test]
    fn test_2() {
        let trips = vec![[2, 1, 5], [3, 3, 7]];
        let capacity = 5;
        let result = car_pooling(trips, capacity);
        assert_eq!(result, true);
    }
    #[test]
    fn test_3() {
        let trips = vec![[2, 1, 5], [3, 3, 7]];
        let capacity = 4;
        let result = car_pooling(trips, capacity);
        assert_eq!(result, false);
    }
    #[test]
    fn test_edge_1() {
        let trips = vec![[2, 1, 5], [3, 3, 7]];
        let capacity = 5;
        let result = car_pooling(trips, capacity);
        assert_eq!(result, true);
    }
}