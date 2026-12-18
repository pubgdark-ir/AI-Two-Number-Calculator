# Testing and Debugging

## Testing Environment
- Operating System: Windows 7 64-bit
- Python Version: 3.8.10
- Testing Framework: unittest

## Unit Tests
Three test cases were created for the calculator:

1. Adding two positive numbers.
2. Adding a negative number to a positive number.
3. Adding two decimal numbers.

## Test Command

python -m unittest discover -s tests

## Test Results
All three unit tests passed successfully.

## Manual Test
The main program was also tested manually.

Input:
- First number: 12
- Second number: 8

Output:
- Result: 20.0

## Debugging
During development, the test command was first executed from the wrong directory.

The issue was resolved by running the command from the project directory.
