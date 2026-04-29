"""
Failure Function for Keyword Matching (KMP)
============================================
Implementation of the failure function algorithm from Figure 3.19 (p. 137)
of Aho et al., "Compilers: Principles, Techniques, & Tools", 2nd ed., 2007.

The failure function f(s) for a keyword b1 b2 ... bn is defined as:
    f(s) = the length of the longest proper prefix of b1...bs
           that is also a suffix of b1...bs.

This function is central to the Knuth-Morris-Pratt (KMP) string matching
algorithm. During lexical analysis, when a partial match of a token fails
at position s, we can resume matching from position f(s) instead of
restarting from scratch -- because we already know that the first f(s)
characters of the keyword match the text we just scanned.

The algorithm runs in O(n) time, where n is the length of the keyword.
"""


def compute_failure(keyword: str) -> list:
    """
    Compute the failure function for the given keyword.

    Uses the algorithm from Figure 3.19 of the Dragon Book:

        t = 0
        f(1) = 0
        for s = 1 to n-1:
            while t > 0 and b[s+1] != b[t+1]:
                t = f(t)
            if b[s+1] == b[t+1]:
                t = t + 1
                f(s+1) = t
            else:
                f(s+1) = 0

    The book uses 1-indexed notation. Internally, we map:
        b[i] (1-indexed) -> keyword[i-1] (0-indexed)

    Parameters
    ----------
    keyword : str
        The keyword string b1 b2 ... bn.

    Returns
    -------
    list of int
        1-indexed failure function values. The returned list has length n+1,
        where index 0 is unused (set to 0) and f[s] for s in 1..n gives
        the failure function value at position s.
    """
    n = len(keyword)

    if n == 0:
        return [0]

    # f[0] is unused; f[1..n] hold the failure function values.
    f = [0] * (n + 1)

    # Step 1: t = 0
    t = 0

    # Step 2: f(1) = 0  (already set by initialization)

    # Step 3: iterate s from 1 to n-1
    for s in range(1, n):
        # b[s+1] in 1-indexed = keyword[s] in 0-indexed
        # b[t+1] in 1-indexed = keyword[t] in 0-indexed

        # Step 4: fall back using the failure function until we find
        # a matching character or exhaust all options (t == 0).
        while t > 0 and keyword[s] != keyword[t]:
            t = f[t]

        # Step 5-8: if the characters match, extend the prefix length;
        # otherwise, no proper prefix matches, so f(s+1) = 0.
        if keyword[s] == keyword[t]:
            t = t + 1
            f[s + 1] = t       # f(s+1) = t
        else:
            f[s + 1] = 0       # f(s+1) = 0

    return f
#what does it means t=1 in s=2? that rn my longests prefix-suffix i know is length 1

def print_failure_table(keyword: str, f: list) -> None:
    """
    Print a formatted failure function table using 1-indexed notation
    to match the book's presentation.

    Example output for keyword "ababaa":

        s      :  1  2  3  4  5  6
        b[s]   :  a  b  a  b  a  a
        f(s)   :  0  0  1  2  3  1
    """
    n = len(keyword)

    # Column width: at least as wide as the widest character or number
    col_w = max(2, len(str(n)))

    # Header: positions 1..n
    positions = "  ".join(str(s).rjust(col_w) for s in range(1, n + 1))
    chars     = "  ".join(keyword[s - 1].rjust(col_w) for s in range(1, n + 1))
    values    = "  ".join(str(f[s]).rjust(col_w) for s in range(1, n + 1))

    label_w = 8  # width for the labels column
    print(f"{'s'.ljust(label_w)}: {positions}")
    print(f"{'b[s]'.ljust(label_w)}: {chars}")
    print(f"{'f(s)'.ljust(label_w)}: {values}")


def verify_book_example() -> bool:
    """
    Verify against the book's example (p. 137):
    keyword = "ababaa", expected f = [0, 0, 1, 2, 3, 1] (1-indexed, positions 1..6).
    """
    keyword = "ababaa"
    expected = [0, 0, 0, 1, 2, 3, 1]  # index 0 unused, then f(1)..f(6)

    f = compute_failure(keyword)

    print("=== Verification: Book Example (p. 137) ===")
    print(f'Keyword: "{keyword}"')
    print()
    print_failure_table(keyword, f)
    print()

    if f == expected:
        print("Result: PASS (matches book example)")
        return True
    else:
        print(f"Result: FAIL")
        print(f"  Expected (1..n): {expected[1:]}")
        print(f"  Got      (1..n): {f[1:]}")
        return False


def interactive_mode() -> None:
    """
    Interactive mode: the user types a keyword and sees its failure table.
    Type 'q' or 'quit' to exit.
    """
    print()
    print("=== Interactive Failure Function Calculator ===")
    print("Type a keyword to compute its failure function.")
    print("Type 'q' or 'quit' to exit.")
    print()

    while True:
        try:
            keyword = input("Keyword: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if keyword.lower() in ("q", "quit", ""):
            break

        f = compute_failure(keyword)
        print()
        print_failure_table(keyword, f)
        print()


if __name__ == "__main__":
    verify_book_example()
    interactive_mode()
