"""Python 2.4 test case — Beniget-supported repo with clean code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 2.4\nvalue = 1\nprint(value)'
    analyze(sample)

    enabled = True
        active = True
    status = enabled and active
        print(status)
