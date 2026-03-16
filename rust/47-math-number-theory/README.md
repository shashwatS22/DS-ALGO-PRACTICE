# Math Number Theory

---

### Key Formulas and Algorithms

---

### GCD & LCM

```
fn gcd(a, b): return a if b == 0 else gcd(b, a % b)
fn lcm(a, b): return a // gcd(a, b) * b
```

---

### Sieve of Eratosthenes (All Primes ≤ N)

```
is_prime = [True] * (n + 1)
is_prime[0] = is_prime[1] = False

for i in range(2, int(n**0.5) + 1):
    if is_prime[i]:
        for j in range(i*i, n+1, i):
            is_prime[j] = False

primes = [i for i in range(n+1) if is_prime[i]]
```

---

### Fast Power (Binary Exponentiation)

```
fn pow(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result
```

---

### Modular Inverse (Fermat's Little Theorem — mod must be prime)

```
inverse(a, mod) = pow(a, mod - 2, mod)
```

---

### Combinatorics — nCr with Modular Arithmetic

```
// Precompute factorials
fact = [1] * (n + 1)
for i in range(1, n+1): fact[i] = fact[i-1] * i % MOD

inv_fact = [1] * (n + 1)
inv_fact[n] = pow(fact[n], MOD-2, MOD)
for i in range(n-1, -1, -1): inv_fact[i] = inv_fact[i+1] * (i+1) % MOD

fn nCr(n, r):
    if r < 0 or r > n: return 0
    return fact[n] * inv_fact[r] % MOD * inv_fact[n-r] % MOD
```

---

### Catalan Numbers

```
C(0) = 1
C(n) = sum(C(i) * C(n-1-i) for i in 0..n)
// Or: C(n) = nC(2n) / (n+1)
// Use cases: valid parentheses, BST count, triangulations
```

---

### Classic Problems

1. Count Primes — LC 204
2. Pow(x, n) — LC 50
3. Factorial Trailing Zeroes — LC 172
4. Excel Sheet Column Number — LC 171
5. Happy Number — LC 202
6. Palindrome Number — LC 9
7. Sqrt(x) — LC 69
8. Ugly Number II — LC 264
9. Super Pow — LC 372
10. Number of Digit One — LC 233

---

---

## Problems in This Folder

| Problem | File |
|---------|------|
| Count Primes | `count_primes.rs` |
| Excel Sheet Column Number | `excel_sheet_column_number.rs` |
| Factorial Trailing Zeroes | `factorial_trailing_zeroes.rs` |
| Number Of Digit One | `number_of_digit_one.rs` |
| Pow X N | `pow_x_n.rs` |
| Super Pow | `super_pow.rs` |
| Ugly Number Ii | `ugly_number_ii.rs` |
