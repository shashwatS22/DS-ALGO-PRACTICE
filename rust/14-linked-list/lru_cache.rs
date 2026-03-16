//! LRU Cache
//! Difficulty: Hard
//!
//! Problem: Design a data structure implementing LRU cache with get(key) and put(key,value) in O(1). Evict least recently used when capacity is exceeded.
//!
//! Example 1:
//!   Input:  ["LRUCache","put","put","get","put","get","put","get","get","get"] [[2...
//!   Output: [null,null,null,1,null,-1,null,-1,3,4]
//!
//! Time: O(1) per op, Space: O(capacity)
//!

pub fn lru_cache() -> i32 {
    todo!()
}


#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn test_1() {
        let result = lru_cache();
        assert_eq!(result, '[null,null,null,1,null,-1,null,-1,3,4]');
    }
    #[test]
    fn test_2() {
        let n = 1;
        let result = lru_cache(n);
        assert_eq!(result, 0);
    }
}