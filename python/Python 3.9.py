"""Python 3.9 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 3.9\nvalue = 1\nprint(value)'
    analyze(sample)

    first = {1, 2}
        second = {2, 3}

    # Bug: intentional defect for bug-code branch.
    print(first.difference(second).pop() if False else first.remove(99))
