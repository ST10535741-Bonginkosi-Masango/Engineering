# Python Validation Learning Notes — 2 December 2026

## Topics covered

### 1. Truthy and falsy checks
- `if not value` checks whether a value is falsy.
- It does not prove that a value follows the application's business rules.
- `return` sends a result back to the caller; `print()` only displays output.

### 2. Type checking
- Use `isinstance(value, expected_type)` to check a value's type.
- For an hourly rate, integers and floats are acceptable numeric types.
- Booleans need special handling because `bool` is a subclass of `int`.

### 3. Conversion and exception handling
- `float("85")` converts numeric text into a float.
- Invalid conversions can raise `ValueError`; unsupported inputs can raise `TypeError`.
- `try/except` handles expected conversion failures.
- Conversion and validation are separate responsibilities.

### 4. Returning multiple values
- A function can return a tuple, for example `(None, "Invalid number")`.
- Python can unpack the tuple: `rate, message = process_hourly_rate(value)`.

### 5. Worker ID validation
- Define the expected format before writing the validator.
- For the current example format `WK001`, checks include string type, length, prefix, and numeric suffix.
- Useful string operations: `.strip()`, `.startswith()`, `.isdigit()`, and slicing such as `worker_id[2:]`.

### 6. Full-name validation
- Check the type before calling string methods.
- Trim surrounding whitespace with `.strip()`.
- Check minimum length with `len()`.
- Iterate through characters to detect digits with `.isdigit()`.
- Avoid unnecessarily restrictive name rules.

### 7. Allowed values
- The `in` and `not in` operators check membership in a collection.
- Availability validation should compare input against explicitly permitted statuses.

## Corrected full-name validator discussed

```python
def validate_full_name(full_name):
    if not isinstance(full_name, str):
        return False

    full_name = full_name.strip()

    if len(full_name) < 2:
        return False

    for character in full_name:
        if character.isdigit():
            return False

    return True
```

## Outstanding independent practice

- Complete and test `convert_to_number()`.
- Complete and test `process_hourly_rate()`.
- Implement and test `validate_worker_id()`.
- Implement and test `validate_full_name()`.
- Implement `validate_availability()` using the allowed values:
  - `Available`
  - `Busy`
  - `Unavailable`

## Project boundaries

- These notes record learning; they do not represent completed production implementation.
- The project's `main.py` was intentionally left untouched.
- Existing project validators have not been changed as part of this learning session.
