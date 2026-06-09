"""Python 2.0 test case — Beniget-supported repo with clean code."""

from math import cos

import beniget
import gast as ast


def analyze(source: str) -> tuple[beniget.DefUseChains, list[str]]:
    module = ast.parse(source)
    duc = beniget.DefUseChains()
    duc.visit(module)

    unused_imports: list[str] = []
    for node in module.body:
        if isinstance(node, ast.ImportFrom) and node.names:
            for name in node.names:
                ud = duc.chains[name]
                if not ud.users():
                    unused_imports.append(ud.name())

    return duc, unused_imports


if __name__ == "__main__":
    sample = "from math import cos, sin; print(cos(3))"
    _, unused = analyze(sample)

    for import_name in unused:
        print(f"Unused import: {import_name}")

    print(cos(3))
