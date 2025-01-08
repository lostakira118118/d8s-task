import math
import itertools
import time

TARGET = 2025
DIGITS = [1, 2, 3, 4, 5]
OPERATORS = ["+", "-", "*", "/", "**"]
BOUND = 10**6  # naive bounding threshold


def compute(a, b, op):
    try:
        if op == '+':
            res = a + b
        elif op == '-':
            res = a - b
        elif op == '*':
            res = a * b
        elif op == '/':
            if abs(b) < 1e-12:
                return None
            res = a / b
        elif op == '**':
            if a < 0 and abs(b - int(b)) > 1e-12:
                return None
            res = a ** b
        else:
            return None
        # Prune if result is way too large in magnitude
        if abs(res) > BOUND:
            return None
        return res
    except:
        return None


def generate_expressions(nums):
    if len(nums) == 1:
        yield nums[0]
    else:
        for i in range(1, len(nums)):
            left_part = nums[:i]
            right_part = nums[i:]

            for (valL, exprL) in generate_expressions(left_part):
                for (valR, exprR) in generate_expressions(right_part):
                    for op in OPERATORS:
                        val = compute(valL, valR, op)
                        if val is not None:
                            yield (val, f"({exprL} {op} {exprR})")
                        if op in ['-', '/', '**']:
                            val2 = compute(valR, valL, op)
                            if val2 is not None:
                                yield (val2, f"({exprR} {op} {exprL})")


def solve_2025_pruned():
    start_time = time.time()
    for perm in itertools.permutations(DIGITS):
        initial = [(float(x), str(x)) for x in perm]
        for (val, expr) in generate_expressions(initial):
            if abs(val - TARGET) < 1e-9:
                print("Solution found!")
                print(f"Permutation: {perm}")
                print(f"Expression = {expr}")
                print(f"Evaluates to: {val}")
                print(f"Time taken: {time.time() - start_time:.4f} seconds")
                return
    print("No solution found.")


if __name__ == "__main__":
    solve_2025_pruned()
