import math
import itertools
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing
import os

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
        # Prune if result is too large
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


def check_permutation(perm):
    try:
        start_t = time.time()
        initial = [(float(x), str(x)) for x in perm]
        for (val, expr) in generate_expressions(initial):
            if abs(val - TARGET) < 1e-9:
                return (perm, expr, val, time.time() - start_t)
        return None
    except Exception as e:
        print(f"Error in worker process: {e}")
        return None


def chunk_permutations(permutations, chunk_size=100):
    """Split permutations into chunks for better load balancing"""
    for i in range(0, len(permutations), chunk_size):
        yield permutations[i:i + chunk_size]


def solve_2025_parallel():
    try:
        # Set start method explicitly
        multiprocessing.set_start_method('spawn', force=True)

        start_time = time.time()
        permutations_list = list(itertools.permutations(DIGITS))

        # Determine optimal number of workers
        num_workers = min(os.cpu_count() or 4, len(permutations_list))

        with ProcessPoolExecutor(max_workers=num_workers) as executor:
            futures = []

            # Submit work in chunks
            for chunk in chunk_permutations(permutations_list):
                for perm in chunk:
                    futures.append(executor.submit(check_permutation, perm))

            try:
                # Process results with timeout
                for future in as_completed(futures, timeout=300):  # 5 minute timeout
                    try:
                        # 1 minute timeout per task
                        result = future.result(timeout=60)
                        if result is not None:
                            (perm, expr, val, duration) = result
                            end_time = time.time()
                            print("Solution found!")
                            print(f"Permutation: {perm}")
                            print(f"Expression = {expr}")
                            print(f"Evaluates to: {val}")
                            print(
                                f"Time taken (worker): {duration:.4f} seconds")
                            print(
                                f"Total time: {end_time - start_time:.4f} seconds")

                            # Cancel remaining tasks
                            for f in futures:
                                f.cancel()
                            return True

                    except Exception as e:
                        print(f"Task failed: {e}")
                        continue

            except TimeoutError:
                print("Search timed out after 5 minutes")
                return False

        print("No solution found.")
        print(f"Total time: {time.time() - start_time:.4f} seconds")
        return False

    except Exception as e:
        print(f"Error in main process: {e}")
        return False


if __name__ == "__main__":
    solve_2025_parallel()
