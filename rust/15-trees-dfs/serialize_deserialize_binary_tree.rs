//! Serialize and Deserialize Binary Tree
//! Difficulty: Hard
//!
//! Problem: Design an algorithm to serialize a binary tree to a string and deserialize it back. The serialization format is your choice.
//!
//! Example 1:
//!   Input:  root = [1, 2, 3, null, null, 4, 5]...
//!   Output: serialize → "1,2,3,null,null,4,5" deserialize → same tree
//!

pub fn serialize_deserialize_binary_tree() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let root = [1, 2, 3, null, null, 4, 5];
        let result = serialize_deserialize_binary_tree(root);
        assert_eq!(result, 'serialize → "1,2,3,null,null,4,5"\ndeserialize → same tree');
    }
    #[test]
    fn test_2() {
        let root = [1, 2, 3, null, null, 4, 5];
        let result = serialize_deserialize_binary_tree(root);
        assert_eq!(result, 'serialize → "1,2,3,null,null,4,5"\ndeserialize → same tree');
    }
}