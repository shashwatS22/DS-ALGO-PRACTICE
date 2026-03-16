//! Cheapest Flights Within K Stops
//! Difficulty: Medium
//!
//! Problem: n cities, flights [from,to,price]. Find cheapest price from src to dst with at most k stops. Return -1 if no route.
//!
//! Example 1:
//!   Input:  n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]] src=0...
//!   Output: 700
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
        let n = 4;
        let flights = vec![[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]];
        let src = 0;
        let dst = 3;
        let k = 1;
        let result = cheapest_flights_k_stops(n, flights, src, dst, k);
        assert_eq!(result, 700);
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