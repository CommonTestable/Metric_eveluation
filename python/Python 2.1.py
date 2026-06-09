"""Python 2.1 test case — Beniget-supported repo with clean code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == "__main__":
    sample = "total = price * quantity - discount_rate\nprint(total)"
    analyze(sample)

    price = 10
    quantity = 5
    discount_rate = 2
    total = price * quantity - discount_rate
    print(total)
