//! Network Delay Time
//! Difficulty: Medium
//!
//! Problem: Given n nodes, edges [u,v,w], and a source k, return the minimum time for all nodes to receive a signal. Return -1 if not all nodes can receive it.
//!
//! Example 1:
//!   Input:  times = [[2,1,1],[2,3,1],[3,4,1]] n = 4 k = 2...
//!   Output: 2
//!
//! Time: O((V+E) log V), Space: O(V)
//!

pub fn network_delay_time() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let times = vec![[2, 1, 1], [2, 3, 1], [3, 4, 1]];
        let n = 4;
        let k = 2;
        let result = network_delay_time(times, n, k);
        assert_eq!(result, 2);
    }
    #[test]
    fn test_2() {
        let times = vec![[2, 1, 1], [2, 3, 1], [3, 4, 1]];
        let n = 4;
        let k = 2;
        let result = network_delay_time(times, n, k);
        assert_eq!(result, 2);
    }
}