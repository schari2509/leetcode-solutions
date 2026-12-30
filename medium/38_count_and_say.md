# 38. Count and Say

**Difficulty:** Medium  
**Topics:** String  

---

## Problem Statement

The **count-and-say** sequence is a sequence of digit strings defined by the recursive formula:

- `countAndSay(1) = "1"`
- `countAndSay(n)` is the run-length encoding of `countAndSay(n - 1)`.

**Run-length encoding (RLE)** is a string compression method that works by replacing each consecutive identical character (repeated 2 or more times) or single character with the concatenation of the character and the number marking the count of the characters (length of the run). More specifically, each maximal group of consecutive identical characters is replaced with the length of the group followed by the character itself. For example, to compress the string `"3322251"`, we replace `"33"` with `"23"`, `"222"` with `"32"`, `"5"` with `"15"`, and `"1"` with `"11"`. Thus the compressed string becomes `"23321511"`.

Given a positive integer `n`, return the `n`th element of the **count-and-say** sequence.

---

## Examples

### Example 1

**Input:**
```text
n = 4
```

**Output:**
```text
"1211"
```

**Explanation:**  
- `countAndSay(1) = "1"`
- `countAndSay(2)` = RLE of `"1"` = `"11"`
- `countAndSay(3)` = RLE of `"11"` = `"21"`
- `countAndSay(4)` = RLE of `"21"` = `"1211"`

### Example 2

**Input:**
```text
n = 1
```

**Output:**
```text
"1"
```

**Explanation:**  
This is the base case.

---

## Constraints

- `1 <= n <= 30`

**Follow up:** Could you solve it iteratively?
