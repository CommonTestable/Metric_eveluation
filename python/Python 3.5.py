"""Python 3.5 test case — Beniget-supported repo with clean code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 3.5\nvalue = 1\nprint(value)'
    analyze(sample)

    value = 10
        offset = 5
    print(f'{value + offset}')
