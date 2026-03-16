//! Excel Sheet Column Number
//! Difficulty: Easy
//!
//! Problem: Convert Excel column title to its column number (A=1, B=2, ..., Z=26, AA=27, ...).
//!
//! Example 1:
//!   Input:  columnTitle = "ZY"...
//!   Output: 701
//!

pub fn excel_sheet_column_number() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let columnTitle = "ZY";
        let result = excel_sheet_column_number(columnTitle);
        assert_eq!(result, 701);
    }
    #[test]
    fn test_2() {
        let columnTitle = "ZY";
        let result = excel_sheet_column_number(columnTitle);
        assert_eq!(result, 701);
    }
}