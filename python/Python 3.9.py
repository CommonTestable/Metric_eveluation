"""Python 3.9 test case — Beniget-supported repo with clean code."""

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
    print(sorted(first.difference(second)))
