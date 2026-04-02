"""
Exercise 3.4.3 — Construct the failure function
=================================================
From Aho et al., "Compilers: Principles, Techniques, & Tools", 2nd ed., 2007.

Exercise 3.4.3: Construct the failure function for the following strings:
  a) abababaab
  b) aaaaaa
  c) abbaabb
"""

import sys
import os

# Ensure we can import from the same directory regardless of where
# the script is invoked from.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from failure_function import compute_failure, print_failure_table


def run_test_case(label: str, keyword: str, expected_values: list) -> bool:
    """
    Run a single test case: compute the failure function, print the table,
    and verify against expected values.

    Parameters
    ----------
    label : str
        Label for the test case (e.g., "a)").
    keyword : str
        The keyword string.
    expected_values : list of int
        Expected failure function values for positions 1..n (no index-0 padding).

    Returns
    -------
    bool
        True if the computed values match the expected values.
    """
    f = compute_failure(keyword)

    # Extract the 1-indexed values (skip index 0)
    computed_values = f[1:]

    print(f'{label} keyword = "{keyword}"')
    print()
    print_failure_table(keyword, f)
    print()

    passed = computed_values == expected_values
    if passed:
        print(f"   Result: PASS")
    else:
        print(f"   Result: FAIL")
        print(f"   Expected: {expected_values}")
        print(f"   Got:      {computed_values}")

    print()
    return passed


def main():
    print("=" * 55)
    print("Exercise 3.4.3 — Failure Function Construction")
    print("=" * 55)
    print()

    test_cases = [
        ("a)", "abababaab", [0, 0, 1, 2, 3, 4, 5, 1, 2]),
        ("b)", "aaaaaa",    [0, 1, 2, 3, 4, 5]),
        ("c)", "abbaabb",   [0, 0, 0, 1, 1, 2, 3]),
    ]

    results = []
    for label, keyword, expected in test_cases:
        passed = run_test_case(label, keyword, expected)
        results.append((label, passed))

    # Summary
    print("-" * 55)
    all_passed = all(p for _, p in results)
    for label, passed in results:
        status = "PASS" if passed else "FAIL"
        print(f"  {label} {status}")

    print()
    if all_passed:
        print("All test cases passed.")
    else:
        print("Some test cases FAILED. Review the output above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
