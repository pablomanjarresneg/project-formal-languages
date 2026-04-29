"""
KMP (Knuth-Morris-Pratt) Algorithm - Figure 3.20 (page 138)
Compilers: Principles, Techniques, & Tools, 2nd ed.

Tests whether a text string a1 a2 ... am contains a keyword b1 b2 ... bn
as a substring, in O(m + n) time.

The algorithm slides the keyword along the text. Variable s tracks how many
characters of the keyword have been matched so far. When a mismatch occurs
after matching s characters, the failure function f(s) tells us the longest
proper prefix of b1...bs that is also a suffix -- so we can "slide" the
keyword right by (s - f(s)) positions and keep f(s) characters matched,
without re-examining any text character.
"""

import sys
import os

# Import compute_failure from assignment-1
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'assignment-1'))
from failure_function import compute_failure, print_failure_table


def kmp_search(text: str, keyword: str) -> bool:
    """
    KMP substring search -- Algorithm from Figure 3.20 of the Dragon Book.

    Tests whether 'keyword' (b1...bn) is a substring of 'text' (a1...am).

    The pseudocode (1-indexed):

        s = 0
        for i = 1 to m:
            while s > 0 and a[i] != b[s+1]:
                s = f(s)
            if a[i] == b[s+1]:
                s = s + 1
            if s == n:
                return "yes"
        return "no"

    Parameters
    ----------
    text : str
        The text to search in (a1 a2 ... am).
    keyword : str
        The keyword to search for (b1 b2 ... bn).

    Returns
    -------
    bool
        True if keyword is found as a substring of text, False otherwise.
    """
    m = len(text)
    n = len(keyword)

    if n == 0:
        return True
    if m == 0:
        return False

    # Compute the failure function for the keyword
    f = compute_failure(keyword)

    # Map to 1-indexed arrays for clarity (matching the book's notation)
    # a[i] = text[i-1],  b[j] = keyword[j-1]
    # But we can work directly with 0-indexed by adjusting indices:
    #   book's a[i]   -> text[i-1]
    #   book's b[s+1] -> keyword[s]   (since s is 0-based state count)

    s = 0  # Number of characters of keyword matched so far (line 1)

    for i in range(1, m + 1):  # line 2: for i = 1 to m
        # line 3: fall back using failure function on mismatch
        while s > 0 and text[i - 1] != keyword[s]:
            s = f[s]

        # line 4: if current text char matches next keyword char, advance
        if text[i - 1] == keyword[s]:
            s = s + 1

        # line 5: if we have matched all n characters, keyword found
        if s == n:
            return True

    # line 6: keyword not found
    return False


def kmp_search_verbose(text: str, keyword: str) -> bool:
    """
    KMP substring search with step-by-step trace output.

    Same algorithm as kmp_search, but prints each comparison and state
    transition for educational purposes (useful during presentations).

    Parameters
    ----------
    text : str
        The text to search in.
    keyword : str
        The keyword to search for.

    Returns
    -------
    bool
        True if keyword is found, False otherwise.
    """
    m = len(text)
    n = len(keyword)

    if n == 0:
        print("  Empty keyword: trivially found.")
        return True
    if m == 0:
        print("  Empty text: keyword not found.")
        return False

    f = compute_failure(keyword)

    print(f"  Text:    \"{text}\"  (m = {m})")
    print(f"  Keyword: \"{keyword}\"  (n = {n})")
    print()

    # Show failure function table
    print("  Failure function:")
    print(f"    f = {f[1:]}")
    print()

    s = 0  # Number of characters matched
    # i is the postion in text and the s is the number of characters matched in keyword that is why s=n
    for i in range(1, m + 1):
        a_i = text[i - 1]  # current text character (a[i] in 1-indexed)

        # Show the alignment of keyword under text
        alignment_pos = i - 1 - s  # where keyword starts in text alignment
        print(f"  Step i={i}: a[{i}] = '{a_i}', s = {s}")

        # Fall back using failure function
        while s > 0 and a_i != keyword[s]:
            old_s = s
            s = f[s]
            slide = old_s - s
            print(f"    Mismatch: a[{i}]='{a_i}' != b[{old_s + 1}]='{keyword[old_s]}'"
                  f"  ->  s = f({old_s}) = {s}"
                  f"  (slide keyword right by {slide})")

        if a_i == keyword[s]:
            s = s + 1
            print(f"    Match: a[{i}]='{a_i}' == b[{s}]='{keyword[s - 1]}'"
                  f"  ->  s = {s}")
        else:
            print(f"    No match: a[{i}]='{a_i}' != b[1]='{keyword[0]}'"
                  f"  ->  s stays 0")

        if s == n:
            pos = i - n + 1  # 1-indexed position in text where match starts
            print()
            print(f"  >>> MATCH FOUND: s == n == {n}")
            print(f"  >>> Keyword \"{keyword}\" found at position {pos} in text.")
            return True

        print()

    print(f"  >>> NO MATCH: reached end of text without s reaching n={n}.")
    return False


def interactive_mode():
    """Interactive mode for testing the KMP algorithm."""
    print()
    print("=" * 55)
    print("  KMP Substring Search - Interactive Mode")
    print("=" * 55)
    print()
    print("Enter text and keyword to test substring matching.")
    print("Type 'q' or 'quit' to exit.")
    print()

    while True:
        try:
            text = input("Text:    ").strip()
            if text.lower() in ('q', 'quit'):
                break
            keyword = input("Keyword: ").strip()
            if keyword.lower() in ('q', 'quit'):
                break
        except (EOFError, KeyboardInterrupt):
            print()
            break

        print()
        print("-" * 55)
        result = kmp_search_verbose(text, keyword)
        print("-" * 55)
        print(f"Result: {'YES' if result else 'NO'}")
        print()


if __name__ == "__main__":
    # Verification with the book example
    print("=" * 55)
    print("  KMP Algorithm - Verification")
    print("=" * 55)
    print()

    keyword = "ababaa"
    f = compute_failure(keyword)
    print(f"Keyword: \"{keyword}\"")
    print()
    print("Failure function:")
    print_failure_table(keyword, f)
    print()

    # Quick tests
    tests = [
        ("abababaab", True),
        ("abababbaa", False),
        ("ababaa", True),
        ("xyzababaaxyz", True),
        ("abab", False),
    ]

    print("Quick verification tests:")
    all_pass = True
    for text, expected in tests:
        result = kmp_search(text, keyword)
        status = "PASS" if result == expected else "FAIL"
        if result != expected:
            all_pass = False
        print(f'  kmp_search("{text}", "{keyword}") = {result}'
              f'  (expected {expected}) [{status}]')
    print()

    if all_pass:
        print("All tests passed.")
    else:
        print("SOME TESTS FAILED.")

    # Enter interactive mode
    interactive_mode()
