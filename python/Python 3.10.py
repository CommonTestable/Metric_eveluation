"""Python 3.10 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 3.10\nvalue = 1\nprint(value)'
    analyze(sample)

    value = 5

    # Bug: intentional defect for bug-code branch.
    match value:
            case 1:
                print('one')
            case _:
                print(undefined)  # noqa: F821
