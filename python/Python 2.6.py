"""Python 2.6 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 2.6\nvalue = 1\nprint(value)'
    analyze(sample)

    numbers = [1, 2, 3]

    # Bug: intentional defect for bug-code branch.
    doubled = [n * multiplier for n in numbers]  # noqa: F821
