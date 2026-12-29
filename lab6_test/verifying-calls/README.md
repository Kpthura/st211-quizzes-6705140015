In automated unit testing, verification can be divided into two main types:

1. **State Verification:** Checks whether a method returns the expected result or changes an object's state correctly. For example, `assert result == 42`.
2. **Behavior (Interaction) Verification:** Checks whether a unit interacts with other components as expected. This includes verifying which methods were called, how many times they were called, and which arguments were passed.

Python's `unittest.mock.Mock` objects work as spies and mocks by recording interactions made with them. This submodule introduces the main `Mock` methods used to verify function calls and explains how to analyze test failures when the expected calls do not match the actual calls.
