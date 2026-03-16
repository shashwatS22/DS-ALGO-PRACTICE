//! Minimum Genetic Mutation
//! Difficulty: Hard
//!
//! Problem: A gene string changes one character at a time through valid mutations (in a bank). Return minimum mutations from start to end, or -1 if impossible.
//!
//! Example 1:
//!   Input:  startGene = "AACCGGTT" endGene   = "AACCGGTA" bank      = ["AACCGGTA"]...
//!   Output: 1
//!
//! Time: O(n), Space: O(n)
//!

pub fn min_genetic_mutation() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let startGene = "AACCGGTT";
        let endGene = "AACCGGTA";
        let bank = vec!['AACCGGTA'];
        let result = min_genetic_mutation(startGene, endGene, bank);
        assert_eq!(result, 1);
    }
    #[test]
    fn test_2() {
        let startGene = "AACCGGTT";
        let endGene = "AACCGGTA";
        let bank = vec!['AACCGGTA'];
        let result = min_genetic_mutation(startGene, endGene, bank);
        assert_eq!(result, 1);
    }
}