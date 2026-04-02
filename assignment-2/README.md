# Assignment 2 - KMP (Knuth-Morris-Pratt) Algorithm

Implementation of the KMP substring matching algorithm from Figure 3.20 (page 138) of [1], and solution to Exercise 3.4.6.

## Environment

- **Operating System:** macOS 26.4
- **Programming Language:** Python 3.9.6
- **No external dependencies** (standard library only)

## Project Structure

```
project-formal-languages/
  assignment-1/
    failure_function.py    # Failure function (Figure 3.19) - required by KMP
  assignment-2/
    kmp.py                 # KMP algorithm implementation (Figure 3.20)
    exercise_3_4_6.py      # Solution to Exercise 3.4.6
    README.md              # This file
```

## How to Run

**Important:** The KMP implementation imports `compute_failure` from `assignment-1/failure_function.py`. Both directories must be present under the same parent folder.

### Run the KMP algorithm (interactive mode)

```bash
cd assignment-2
python3 kmp.py
```

This will first run verification tests with the keyword `ababaa`, then enter interactive mode where you can input any text and keyword to test.

### Run Exercise 3.4.6

```bash
cd assignment-2
python3 exercise_3_4_6.py
```

This runs the KMP algorithm on both test cases from Exercise 3.4.6 with verbose output showing each step of the matching process.

## Algorithm Explanation

### Background: The Trie and Failure Function

The KMP algorithm builds on the concept of a **trie** — a transition diagram for keyword recognition. For keyword `b1 b2 ... bn`, the trie is a linear chain of states:

```
    a       b       a       b       a       a
(0) ──→ (1) ──→ (2) ──→ (3) ──→ (4) ──→ (5) ──→ ((6))
                                                   ↑
                                             accepting state
```

The **failure function** `f(s)` (computed in Assignment 1) maps each state `s` to the state representing the longest proper prefix of `b1...bs` that is also a suffix. This is what allows KMP to avoid re-scanning text characters on mismatch.

### The Problem

Given a text string `a1 a2 ... am` and a keyword `b1 b2 ... bn`, determine whether the keyword appears as a substring of the text.

A naive approach compares the keyword at every position in the text, requiring O(m * n) time in the worst case. The KMP algorithm solves this in O(m + n) time by avoiding redundant comparisons.

### How KMP Works

The algorithm maintains a variable `s` that tracks how many consecutive characters of the keyword have been matched so far. It scans the text left to right, one character at a time:

1. **Match:** If the current text character matches the next expected keyword character (`a[i] == b[s+1]`), increment `s`.
2. **Full match:** If `s == n`, the entire keyword has been found.
3. **Mismatch (the key insight):** If a mismatch occurs after matching `s` characters, the algorithm does NOT restart from scratch. Instead, it uses the **failure function** `f(s)` to determine how far to "slide" the keyword to the right.

### The Sliding Mechanism

When a mismatch happens at position `s+1` of the keyword, we know that the text contains `b1...bs` ending at the current position. The failure function `f(s)` gives the length of the longest proper prefix of `b1...bs` that is also a suffix of `b1...bs`.

This means we can slide the keyword right by `s - f(s)` positions and still have `f(s)` characters already matched. The algorithm never moves backward in the text, which guarantees O(m + n) time.

Pseudocode from Figure 3.20 (page 138):

```
s = 0
for i = 1 to m:
    while s > 0 and a[i] != b[s+1]:
        s = f(s)
    if a[i] == b[s+1]:
        s = s + 1
    if s == n:
        return "yes"
return "no"
```

### Role in Lexical Analysis

In a compiler, the lexical analyzer (scanner) must recognize tokens -- keywords, operators, identifiers -- in the source code. The KMP algorithm and its generalization (the Aho-Corasick algorithm) provide efficient mechanisms for this pattern matching. Rather than testing each keyword independently against the input stream, these algorithms process the input in a single pass, making token recognition efficient even with large keyword sets.

The failure function is central to this efficiency: it encodes the structure of the keyword itself, allowing the algorithm to skip over portions of the text that have already been implicitly matched.

## Exercise 3.4.6

**Problem:** Apply Algorithm KMP to test whether keyword `ababaa` is a substring of:

- a) `abababaab`
- b) `abababbaa`

**Failure function for `ababaa`:**

| s    | 1 | 2 | 3 | 4 | 5 | 6 |
|------|---|---|---|---|---|---|
| b[s] | a | b | a | b | a | a |
| f(s) | 0 | 0 | 1 | 2 | 3 | 1 |

**Results:**

- a) `abababaab` -- **YES**, the keyword is found (match at position 3).
- b) `abababbaa` -- **NO**, the keyword is not found.

Run `python3 exercise_3_4_6.py` to see the full step-by-step trace of each comparison.

## References

[1] Aho, Alfred V., and Alfred V. Aho, eds. *Compilers: Principles, Techniques, & Tools*. 2nd ed. Boston: Pearson/Addison Wesley, 2007.
