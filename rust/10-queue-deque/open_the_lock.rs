//! Open the Lock
//! Difficulty: Hard
//!
//! Problem: You have a 4-wheel lock (each 0–9). You start at "0000". Given a list of deadends and a target, find the minimum number of turns to reach the target. Return -1 if impossible.
//!
//! Example 1:
//!   Input:  deadends = ["0201","0101","0102","1212","2002"] target = "0202"...
//!   Output: 6
//!
//! Time: O(10⁴), Space: O(10⁴)
//!

pub fn open_the_lock() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let deadends = vec!['0201', '0101', '0102', '1212', '2002'];
        let target = "0202";
        let result = open_the_lock(deadends, target);
        assert_eq!(result, 6);
    }
    #[test]
    fn test_2() {
        let deadends = vec!['0201', '0101', '0102', '1212', '2002'];
        let target = "0202";
        let result = open_the_lock(deadends, target);
        assert_eq!(result, 6);
    }
}