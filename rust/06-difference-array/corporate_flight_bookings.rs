//! Corporate Flight Bookings
//! Difficulty: Medium
//!
//! Problem: n flights. bookings[i] = [first, last, seats] means seats are booked for all flights from first to last. Return the total bookings for each flight.
//!
//! Example 1:
//!   Input:  bookings = [[1,2,10],[2,3,20],[2,5,25]] n = 5...
//!   Output: [10, 55, 45, 25, 25]
//!
//! Time: O(n), Space: O(n)
//!

pub fn corporate_flight_bookings() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let bookings = vec![[1, 2, 10], [2, 3, 20], [2, 5, 25]];
        let n = 5;
        let result = corporate_flight_bookings(bookings, n);
        assert_eq!(result, vec![10, 55, 45, 25, 25]);
    }
    #[test]
    fn test_2() {
        let bookings = vec![[1, 2, 10], [2, 3, 20], [2, 5, 25]];
        let n = 5;
        let result = corporate_flight_bookings(bookings, n);
        assert_eq!(result, vec![10, 55, 45, 25, 25]);
    }
}