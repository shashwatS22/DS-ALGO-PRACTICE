//! Cheapest Flights Within K Stops
//! Difficulty: Medium
//!

//!
//! Example 1:
//!   Input:  n=3, flights=[[0,1,100],[1,2,100],[0,2,500]] src=0, dst=2, k=1...
//!   Output: 200
//!
//! Time: O(KE), Space: O(V)
//!

pub fn cheapest_flights_k_stops() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let n = 3;
        let flights = vec![[0, 1, 100], [1, 2, 100], [0, 2, 500]];
        let src = 0;
        let dst = 2;
        let k = 1;
        let result = cheapest_flights_k_stops(n, flights, src, dst, k);
        assert_eq!(result, 200);
    }
    #[test]
    fn test_2() {
        let n = 3;
        let flights = vec![[0, 1, 100], [1, 2, 100], [0, 2, 500]];
        let src = 0;
        let dst = 2;
        let k = 1;
        let result = cheapest_flights_k_stops(n, flights, src, dst, k);
        assert_eq!(result, 200);
    }
}