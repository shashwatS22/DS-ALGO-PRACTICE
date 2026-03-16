//! Find All Possible Recipes
//! Difficulty: Medium
//!
//! Problem: Given recipes (each needs ingredients), available supplies, and ingredient lists, return all recipes you can create.
//!
//! Example 1:
//!   Input:  recipes = ["bread"] ingredients = [["yeast","flour"]] supplies = ["yea...
//!   Output: ["bread"]
//!

pub fn find_all_recipes() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let recipes = vec!['bread'];
        let ingredients = vec![['yeast', 'flour']];
        let supplies = vec!['yeast', 'flour', 'corn'];
        let result = find_all_recipes(recipes, ingredients, supplies);
        assert_eq!(result, vec!['bread']);
    }
    #[test]
    fn test_2() {
        let recipes = vec!['bread'];
        let ingredients = vec![['yeast', 'flour']];
        let supplies = vec!['yeast', 'flour', 'corn'];
        let result = find_all_recipes(recipes, ingredients, supplies);
        assert_eq!(result, vec!['bread']);
    }
}