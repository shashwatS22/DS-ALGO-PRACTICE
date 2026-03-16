//! Reconstruct Itinerary
//! Difficulty: Hard
//!
//! Problem: Given a list of airline tickets [from, to], reconstruct the itinerary starting from "JFK" in lexicographic order. All tickets must be used.
//!
//! Example 1:
//!   Input:  tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]...
//!   Output: ["JFK","MUC","LHR","SFO","SJC"]
//!
//! Time: O(E log E), Space: O(V+E)
//!

pub fn reconstruct_itinerary() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let tickets = vec![['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']];
        let result = reconstruct_itinerary(tickets);
        assert_eq!(result, vec!['JFK', 'MUC', 'LHR', 'SFO', 'SJC']);
    }
    #[test]
    fn test_2() {
        let tickets = vec![['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']];
        let result = reconstruct_itinerary(tickets);
        assert_eq!(result, vec!['JFK', 'MUC', 'LHR', 'SFO', 'SJC']);
    }
}