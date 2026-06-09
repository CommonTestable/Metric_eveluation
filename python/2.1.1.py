"""Python 2.1.1 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == "__main__":
    sample = "values = [1, 2, 3]\nresult = sum(values)"
    analyze(sample)

    values = [1, 2, 3]
    # Bug: off-by-one index access.
    result = values[3] + sum(values)
    print(result)
