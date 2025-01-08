import itertools
import time

TARGET = 2025
DIGITS = [1, 2, 3, 4, 5]
OPERATORS = ["+", "-", "*", "/", "**"]


def compute(a, b, op):
    """
    Safely compute a op b, returning None if invalid
    (e.g. division by zero, negative base fractional exponent, etc.).
    """
    try:
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            if abs(b) < 1e-12:  
                return None
            return a / b
        elif op == '**':
            if a < 0 and abs(b - int(b)) > 1e-12:
                return None
            return a ** b
    except:
        return None


def generate_expressions(nums):
    """
    Recursively generate (value, expr) pairs for all ways to
    parenthesize and combine the list of numbers 'nums'.
    Each element in 'nums' is already a (value, expr) pair.
    """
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

def solve_2025():
    for perm in itertools.permutations(DIGITS):
        initial = [(float(x), str(x)) for x in perm]

        for (val, expr) in generate_expressions(initial):
            if abs(val - TARGET) < 1e-9:
                end_time = time.time()
                print("Solution found!")
                print(f"Permutation: {perm}")
                print(f"Expression = {expr}")
                print(f"Evaluates to: {val}")
                return 
    print("No solution found.")


if __name__ == "__main__":
    solve_2025()
