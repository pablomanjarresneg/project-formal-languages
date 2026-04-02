# Formal Languages - KMP String Matching

Implementation of the **failure function** and **KMP (Knuth-Morris-Pratt) algorithm** from Section 3.4.5 of the Dragon Book, used for efficient token recognition in the lexical analysis phase of a compiler.

## Project Structure

```
project-formal-languages/
├── assignment-1/          # Failure Function (Figure 3.19)
│   ├── README.md
│   ├── failure_function.py
│   └── exercise_3_4_3.py
├── assignment-2/          # KMP Algorithm (Figure 3.20)
│   ├── README.md
│   ├── kmp.py
│   └── exercise_3_4_6.py
└── references/            # Course materials
```

## Environment

| Tool | Version |
|------|---------|
| OS | macOS 26.4 (Darwin 25.4.0) |
| Python | 3.9.6 |

No external dependencies required.

## Quick Start

```bash
# Assignment 1 - Failure Function
python3 assignment-1/failure_function.py        # Interactive mode
python3 assignment-1/exercise_3_4_3.py          # Exercise 3.4.3 solution

# Assignment 2 - KMP Algorithm
python3 assignment-2/kmp.py                     # Interactive mode
python3 assignment-2/exercise_3_4_6.py          # Exercise 3.4.6 solution
```

## Overview

### Assignment 1: Failure Function

The failure function `f(s)` computes, for each position `s` in a keyword, the length of the longest proper prefix of `b₁...bₛ` that is also a suffix. This allows the KMP algorithm to avoid re-scanning characters when a partial match fails.

**Exercise 3.4.3** constructs the failure function for: `abababaab`, `aaaaaa`, `abbaabb`.

### Assignment 2: KMP Algorithm

The KMP algorithm uses the failure function to search for a keyword in a text string in **O(m + n)** time, where `m` is the text length and `n` is the keyword length. When a mismatch occurs after matching `s` characters, the keyword "slides" right by `s - f(s)` positions.

**Exercise 3.4.6** tests whether `ababaa` is a substring of `abababaab` (yes) and `abababbaa` (no).

## Reference

[1] Aho, Alfred V., et al. *Compilers: Principles, Techniques, & Tools*. 2nd ed. Boston: Pearson/Addison Wesley, 2007.
