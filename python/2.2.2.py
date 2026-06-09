"""Python 2.2.2 test case — Beniget-supported repo with clean code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == "__main__":
    sample = "name = 'metric'\nmessage = name.upper()"
    analyze(sample)

    name = "metric"
    message = name.upper()
    print(message)
