#!/usr/bin/env python3
"""Rule/template generator: emits a CLI calculator from calculator_spec.json."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SPEC = ROOT / "calculator_spec.json"
OUT = ROOT / "generated_calc.py"
BINOP_MAP = {"+": ("ast.Add", "operator.add"), "-": ("ast.Sub", "operator.sub"), "*": ("ast.Mult", "operator.mul"), "/": ("ast.Div", "operator.truediv")}
UNARY_MAP = {"+": ("ast.UAdd", "operator.pos"), "-": ("ast.USub", "operator.neg")}

def generate(spec):
    binops = [BINOP_MAP[x] for x in spec["binary_operators"]]
    unaryops = [UNARY_MAP[x] for x in spec["unary_operators"]]
    if not spec.get("parentheses"):
        raise ValueError("this generator template requires parentheses support")
    if spec.get("division_by_zero") != "explicit-error":
        raise ValueError("unsupported division-by-zero policy")
    binop_lines = "\n".join(f"    {name}: {func}," for name, func in binops)
    unary_lines = "\n".join(f"    {name}: {func}," for name, func in unaryops)
    source = '''#!/usr/bin/env python3
"""Generated CLI calculator. Regenerate from calculator_spec.json."""
import ast
import operator
import sys
BINOPS = {
__BINOPS__
}
UNARYOPS = {
__UNARYOPS__
}
class CalculatorError(Exception):
    pass
def evaluate(source: str):
    try:
        tree = ast.parse(source, mode="eval")
    except SyntaxError as exc:
        raise CalculatorError("invalid expression") from exc
    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in BINOPS:
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Div) and right == 0:
                raise CalculatorError("division by zero")
            return BINOPS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in UNARYOPS:
            return UNARYOPS[type(node.op)](visit(node.operand))
        raise CalculatorError("unsupported expression")
    try:
        return visit(tree)
    except CalculatorError:
        raise
    except (ArithmeticError, OverflowError, ValueError) as exc:
        raise CalculatorError("calculation error") from exc
def main():
    source = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    try:
        print(evaluate(source))
        return 0
    except CalculatorError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
if __name__ == "__main__":
    raise SystemExit(main())
'''
    return source.replace("__BINOPS__", binop_lines).replace("__UNARYOPS__", unary_lines)

if __name__ == "__main__":
    OUT.write_text(generate(json.loads(SPEC.read_text())))
    print(f"generated {OUT.name}")
