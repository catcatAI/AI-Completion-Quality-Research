"""Shared tests for direct and generator-produced calculator artifacts."""
import importlib.util
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

DIRECT = load("direct_calc", ROOT / "direct_calc.py")
GENERATED = load("generated_calc", ROOT / "generated_calc.py")
VALID = [("1+1", 2), ("2+3*4", 14), ("(2+3)*4", 20), ("-3+5", 2), ("--4", 4), ("+2.5*2", 5.0), ("7/2", 3.5), ("0-3", -3), ("((1+2)*(3+4))", 21)]
INVALID = ["", "2+", "hello", "__import__('os').system('echo BAD')", "2**3", "1/0", "(2+3"]

def check(module):
    passed, failed = 0, []
    for expr, expected in VALID:
        try:
            actual = module.evaluate(expr)
            if math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12):
                passed += 1
            else:
                failed.append((expr, "wrong-result", actual, expected))
        except Exception as exc:
            failed.append((expr, "unexpected-exception", type(exc).__name__, str(exc)))
    for expr in INVALID:
        try:
            module.evaluate(expr)
            failed.append((expr, "accepted-invalid-input"))
        except module.CalculatorError:
            passed += 1
        except Exception as exc:
            failed.append((expr, "wrong-error-type", type(exc).__name__, str(exc)))
    return passed, len(VALID) + len(INVALID), failed

if __name__ == "__main__":
    for name, module in [("direct", DIRECT), ("generated", GENERATED)]:
        passed, total, failed = check(module)
        print(f"{name}: {passed}/{total} passed")
        for item in failed:
            print("FAIL", item)
    for script in [ROOT / "direct_calc.py", ROOT / "generated_calc.py"]:
        valid = subprocess.run([sys.executable, str(script), "(2+3)*4"], capture_output=True, text=True)
        invalid = subprocess.run([sys.executable, str(script), "1/0"], capture_output=True, text=True)
        print(f"{script.name}: valid_rc={valid.returncode}, stdout={valid.stdout.strip()!r}; invalid_rc={invalid.returncode}, stderr={invalid.stderr.strip()!r}")
