"""Python 2.1 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == "__main__":
    sample = "total = price * quantity\nprint(total)"
    analyze(sample)

    price = 10
    quantity = 5
    # Bug: uses undefined discount_rate in calculation.
    total = price * quantity - discount_rate  # noqa: F821
    print(total)
