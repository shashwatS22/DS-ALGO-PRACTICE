//! Gas Station
//! Difficulty: Medium
//!
//! Problem: n gas stations in a circle. gas[i] = gas at station i, cost[i] = gas to travel to next station. Find starting station index that lets you complete the circuit once. Return -1 if impossible.
//!
//! Example 1:
//!   Input:  gas  = [1, 2, 3, 4, 5] cost = [3, 4, 5, 1, 2]...
//!   Output: 3
//!
//! Time: O(n), Space: O(1)
//!

pub fn gas_station() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let gas = vec![1, 2, 3, 4, 5];
        let cost = vec![3, 4, 5, 1, 2];
        let result = gas_station(gas, cost);
        assert_eq!(result, 3);
    }
    #[test]
    fn test_2() {
        let gas = vec![1, 2, 3, 4, 5];
        let cost = vec![3, 4, 5, 1, 2];
        let result = gas_station(gas, cost);
        assert_eq!(result, 3);
    }
}