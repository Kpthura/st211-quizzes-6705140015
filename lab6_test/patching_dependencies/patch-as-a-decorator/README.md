The `@patch` decorator from Python's `unittest.mock` package provides a simple way to replace functions or classes during a test. When a test uses `@patch("target.path")`, it temporarily replaces the original object with a mock and passes that mock into the test function as an argument. After the test finishes, the original object is automatically restored, even if an error occurs.

This submodule demonstrates how to use `@patch` to mock functions that return environmental values, such as temperatures, and time-related values, such as calendar years.
