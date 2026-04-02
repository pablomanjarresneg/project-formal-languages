"""
Exercise 3.4.6 (page 138) - Solution
Compilers: Principles, Techniques, & Tools, 2nd ed.

"Apply Algorithm KMP to test whether keyword ababaa is a substring of:"
  a) abababaab
  b) abababbaa
"""

import sys
import os

# Import from assignment-2's kmp module
sys.path.insert(0, os.path.dirname(__file__))
from kmp import kmp_search, kmp_search_verbose

# Import failure function utilities from assignment-1
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'assignment-1'))
from failure_function import compute_failure, print_failure_table


def main():
    keyword = "ababaa"

    print("=" * 60)
    print("  Exercise 3.4.6 - KMP Substring Search")
    print("  Compilers: Principles, Techniques, & Tools, 2nd ed.")
    print("=" * 60)
    print()
    print(f'Keyword: "{keyword}"')
    print()

    # Show failure function
    f = compute_failure(keyword)
    print("Failure function for the keyword:")
    print_failure_table(keyword, f)
    print(f"  f(1..{len(keyword)}) = {f[1:]}")
    print()

    # Define test cases from Exercise 3.4.6
    test_cases = [
        ("a", "abababaab", True),
        ("b", "abababbaa", False),
    ]

    all_correct = True

    for label, text, expected in test_cases:
        print("=" * 60)
        print(f"  Part {label}) Text = \"{text}\"")
        print("=" * 60)
        print()

        # Run verbose KMP search
        result = kmp_search_verbose(text, keyword)

        print()
        found_str = "YES" if result else "NO"
        expected_str = "YES" if expected else "NO"
        status = "CORRECT" if result == expected else "INCORRECT"

        if result != expected:
            all_correct = False

        print(f"  Answer: {found_str} - keyword "
              f"{'IS' if result else 'is NOT'} a substring of \"{text}\"")
        print(f"  Expected: {expected_str}")
        print(f"  Verification: {status}")
        print()

    # Summary
    print("=" * 60)
    print("  Summary")
    print("=" * 60)
    print()
    print(f'  Keyword: "{keyword}"')
    print(f"  Failure function: {f[1:]}")
    print()
    for label, text, expected in test_cases:
        result = kmp_search(text, keyword)
        symbol = "YES" if result else "NO"
        print(f"  {label}) \"{text}\"  ->  {symbol}")
    print()
    if all_correct:
        print("  All results match expected values.")
    else:
        print("  WARNING: Some results do not match expected values.")


if __name__ == "__main__":
    main()
