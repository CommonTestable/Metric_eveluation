"""Python 2.0 test case — Beniget-supported repo with intentional bug code."""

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

    from math import cos, sin, tan

    # Bug: intentional defect for bug-code branch.
    result = cos(3) + undefined_variable  # noqa: F821
