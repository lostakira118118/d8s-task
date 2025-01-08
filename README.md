# Solve 2025 Puzzle

This Python script attempts to form the number **2025** using the digits **1, 2, 3, 4, 5** exactly once and the operators **`+`, `-`, `*`, `/`, `**`\*\* (exponent).

---

## Approaches

1. Brute Force (not optimum, and not implemented)

   - Generate all permutations of the digits `[1, 2, 3, 4, 5]`.
   - For each permutation, generate all possible parenthesized expressions.
   - Evaluate each expression and check if it equals **2025**.

2. Backtracking + Bruteforce + Bounded [for branch and bound, if the number is higher then we can prune that branch] (Optimized)

   - Use a recursive approach to generate all possible expressions.
   - Check for invalid operations (like division by zero or negative base with non-integer exponent) early.
   - Stop as soon as a valid expression equals **2025**.

3. Parallel Processing (since we have only 5! = 120 permutations, this wasn't that effective, and the number 2 solution as efficient as this one)
   - Use the `multiprocessing` module to parallelize the search for a solution.
   - Split the permutations into chunks and process them in parallel.
   - Stop all processes as soon as a solution is found.

---

## How the solution works

1. **Permutation of Digits**

   - The code first generates all permutations of the list `[1, 2, 3, 4, 5]` so that every possible ordering of these digits is tried.

2. **Recursive Expression Generation**

   - For each permutation, it calls `generate_expressions`, which builds **all** valid expressions by:
     - Recursively splitting the list of numbers into left and right parts.
     - Recursively generating all expressions for the left part and the right part.
     - Combining those partial expressions with every operator (`+`, `-`, `*`, `/`, `**`).
     - Checking for invalid operations (like division by zero, or negative base with non-integer exponent for `**`).

3. **Checking for Target**
   - If an expression evaluates (within floating-point tolerance) to **2025**, the solver prints out the permutation used, the expression, and the final value, then stops.
   - If no expression can be formed that equals 2025, it prints **"No solution found."**

---

## Code Explanation

- **`compute(a, b, op)`**  
  Safely applies an operator to two numeric values. Returns `None` for invalid or disallowed cases to avoid crashes (e.g., division by zero or negative base with a non-integer exponent).

- **`generate_expressions(nums)`**  
  Generates all possible `(value, expression_string)` pairs given a list `nums`, where each element is already a tuple `(value, "string_representation")`.

  - If only one element remains, it yields that pair.
  - Otherwise, it splits the list at every possible index, recursively obtains all pairs from each side, and combines them with each operator.

- **`solve_2025()`**  
  Tries every permutation of `[1, 2, 3, 4, 5]`. For each permutation:
  1. Converts each digit into `(float_value, "digit_as_string")`.
  2. Calls `generate_expressions` to explore every parenthesized expression.
  3. Checks if the resulting value equals **2025** within a small tolerance (`1e-9`).
  4. Stops on the first successful expression or prints "No solution found." if none match.

---

## Usage

1. Run the script directly with Python:

```bash
python solve_2025.py
```

---

## Output

- If a solution is found, the script prints the permutation, expression, and the final value:

```bash
Solution found!
Permutation: (3, 4, 5, 1, 2)
Expression = ((3 ** 4) * (5 ** 2) * 1)
Evaluates to: 2025.0
```
