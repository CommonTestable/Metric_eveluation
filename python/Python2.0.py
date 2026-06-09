"""Python 2.0 test case — Beniget-supported repo with clean code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = 'from math import cos, sin; print(cos(3))'
    analyze(sample)

    from math import cos
    print(cos(3))
