#!/usr/bin/env python3
"""Generated CLI calculator. Do not edit; regenerate from calculator_spec.json."""
import ast
import operator
import sys

BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}
UNARYOPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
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
