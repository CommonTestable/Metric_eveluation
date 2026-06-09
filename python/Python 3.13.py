"""Python 3.13 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 3.13\nvalue = 1\nprint(value)'
    analyze(sample)

    numbers = [1, 2, 3]

    # Bug: intentional defect for bug-code branch.
    print(sum(numbers) / len(empty_list))  # noqa: F821
