# Stage 2: Basic Calculator Implementation

## Implementation
A basic two-number calculator was implemented in Python.

The `calculator.py` file contains the `add(a, b)` function.

The `main.py` file provides a command-line interface for entering two numbers and selecting a calculation method.

## Automated Testing
Command used:

```cmd
python -m unittest discover -s tests
```

Actual result:

```text
Ran 3 tests in 0.001s

OK
```

All three automated tests passed successfully.

## Manual Testing
Command used:

```cmd
python main.py
```

Test inputs:
- First number: 12
- Second number: 8
- Selected option: 1 (Direct calculator)

Actual output:

```text
Result: 20.0
```

## Conclusion
The basic calculator was executed successfully, and both automated and manual tests passed.