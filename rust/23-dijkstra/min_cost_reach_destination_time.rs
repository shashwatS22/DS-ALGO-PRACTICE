//! Minimum Cost to Reach Destination in Time
//! Difficulty: Hard
//!
//! Problem: n cities, edges [u,v,time], maxTime. Each city has a fee. Find minimum fee path from 0 to n-1 within maxTime.
//!
//! Example 1:
//!   Input:  maxTime=30, edges=[[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15...
//!   Output: 11
//!

pub fn min_cost_reach_destination_time() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let maxTime = 30;
        let edges = vec![[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]];
        let passingFees = vec![5, 1, 2, 20, 20, 3];
        let result = min_cost_reach_destination_time(maxTime, edges, passingFees);
        assert_eq!(result, 11);
    }
    #[test]
    fn test_2() {
        let maxTime = 30;
        let edges = vec![[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]];
        let passingFees = vec![5, 1, 2, 20, 20, 3];
        let result = min_cost_reach_destination_time(maxTime, edges, passingFees);
        assert_eq!(result, 11);
    }
}