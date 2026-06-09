"""Python 2.2 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = "items = ['a', 'b']\nprint(items[-1])"
    analyze(sample)

    items = ['a', 'b']

    # Bug: intentional defect for bug-code branch.
    last = items[2]
