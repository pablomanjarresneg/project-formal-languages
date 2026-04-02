# Assignment 1 — Failure Function (KMP)

Implementation of the failure function algorithm from Section 3.4.5 of the Dragon Book, used in lexical analysis for efficient keyword matching.

## Environment

- **OS:** macOS 26.4
- **Python:** 3.9.6

No external dependencies are required.

## How to Run

From the `assignment-1/` directory:

```bash
# Run the failure function with the book's verification example,
# then enter interactive mode to test your own keywords:
python3 failure_function.py

# Run Exercise 3.4.3 — computes and verifies all three test cases:
python3 exercise_3_4_3.py
```

## Algorithm Explanation

### The Trie (Transition Diagram)

The algorithm operates on a **trie** — a tree-structured transition diagram used for keyword recognition. For a single keyword `b1 b2 ... bn`, the trie is a linear chain of `n + 1` states (0 through n). State 0 is the initial state and state n is the accepting state (keyword found). Each state `s` has a transition to state `s + 1` labeled with symbol `b_{s+1}`.

For example, the trie for keyword `ababaa`:

```
    a       b       a       b       a       a
(0) ──→ (1) ──→ (2) ──→ (3) ──→ (4) ──→ (5) ──→ ((6))
                                                   ↑
                                             accepting state
```

### What is the failure function?

Given a keyword `b1 b2 ... bn`, the failure function `f(s)` is defined for each position `s` (from 1 to n) as:

> **f(s) = the length of the longest proper prefix of `b1...bs` that is also a suffix of `b1...bs`.**

A "proper" prefix means the entire string `b1...bs` itself is excluded — we only consider prefixes strictly shorter than the full string up to position s.

The reason `f(s)` is important: if we are trying to match keyword `b1 b2 ... bn` and we have matched the first `s` positions but then fail (the next character doesn't match `b_{s+1}`), then `f(s)` is the longest prefix of the keyword that could possibly match the text string up to where we are. The next text character must be `b_{f(s)+1}`, or we must consider an even shorter prefix `b_{f(f(s))}`.

For example, with keyword `ababaa`:

| s    | 1 | 2 | 3 | 4 | 5 | 6 |
|------|---|---|---|---|---|---|
| b[s] | a | b | a | b | a | a |
| f(s) | 0 | 0 | 1 | 2 | 3 | 1 |

For instance, states 3 and 1 represent prefixes `aba` and `a`, respectively. `f(3) = 1` because `a` is the longest proper prefix of `aba` that is also a suffix of `aba`. Also, `f(2) = 0` because the longest proper prefix of `ab` that is also a suffix is the empty string.

Visually, the failure function links each state back to the state representing its longest proper prefix-suffix:

```
    a       b       a       b       a       a
(0) ──→ (1) ──→ (2) ──→ (3) ──→ (4) ──→ (5) ──→ ((6))
  ↑      │       │       │       │       │       │
  │      │       │       │       │       │       │
  └──────┘       │       └───────│───────│───────┘
  f(1)=0         │       f(3)=1 │       │ f(6)=1
                 │               │       │
  └──────────────┘               │       │
  f(2)=0                         │       │
                                 │       │
                     └───────────┘       │
                     f(4)=2              │
                                         │
                         └───────────────┘
                         f(5)=3
```

### How is it used in lexical analysis?

In a compiler's lexical analyzer, tokens must be recognized efficiently from the input stream. The failure function is the core component of the Knuth-Morris-Pratt (KMP) algorithm, which matches keywords (tokens) against the input text.

When the lexer is scanning input and has matched the first `s` characters of a keyword but then encounters a mismatch, it does **not** need to restart the comparison from scratch. Instead, it jumps back to position `f(s)` in the keyword — because it already knows that the first `f(s)` characters of the keyword match the text that was just scanned. This avoids redundant comparisons and guarantees that each input character is examined at most twice.

### Time complexity

The algorithm to compute the failure function runs in **O(n)** time, where `n` is the length of the keyword. Although the inner `while` loop might seem to add complexity, the variable `t` can only be incremented once per iteration of the outer `for` loop, so the total number of decrements across all iterations is bounded by `n`. The subsequent pattern matching using the failure function also runs in O(n + m) time, where m is the length of the input text.

## Reference

[1] A. V. Aho, M. S. Lam, R. Sethi, and J. D. Ullman, *Compilers: Principles, Techniques, & Tools*, 2nd ed. Boston, MA: Pearson/Addison-Wesley, 2007.
