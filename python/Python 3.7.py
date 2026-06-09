"""Python 3.7 test case — Beniget-supported repo with intentional bug code."""

import beniget
import gast as ast


def analyze(source: str) -> beniget.DefUseChains:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)
    return duc


if __name__ == '__main__':
    sample = '# sample for Python 3.7\nvalue = 1\nprint(value)'
    analyze(sample)

    from dataclasses import dataclass
    
        @dataclass
        class Point:
            x: int
            y: int

    # Bug: intentional defect for bug-code branch.
    point = Point(1, 2)
        print(point.z)
