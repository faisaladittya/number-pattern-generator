# Number Pattern Generator

A Python function (`number_pattern(n)`) that validates the input `n` and returns a space-separated string of integers from `1` through `n`.

## Rules & Validation
- If `n` is not an integer (including booleans), returns `'Argument must be an integer value.'`.
- If `n < 1`, returns `'Argument must be an integer greater than 0.'`.
- Otherwise, uses a `for` loop to build and return `'1 2 ... n'`.

## Example
```python
print(number_pattern(4))  # 1 2 3 4
```
