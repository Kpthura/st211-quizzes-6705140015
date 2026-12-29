This directory contains the practical exercises for **Lab 04: Fixtures & Test Data Management**. The main purpose of this lab is to understand how Pytest fixtures help organize test setup, manage test resources, reduce repeated code, and keep tests independent. It introduces the use of `@pytest.fixture` to create and provide the objects or resources needed by test functions automatically.

### Key Learning Objectives

1. **Basic Fixtures and Dependency Injection:** Learning how to separate object creation from test logic and allow Pytest to provide required resources automatically.
2. **Setup and Teardown:** Using the `yield` statement to manage temporary files and clean up resources after tests finish.
3. **Fixture Scopes:** Understanding different fixture scopes (`function`, `class`, `module`, `package`, and `session`) to control how often fixtures are executed.
4. **Sharing Fixtures with `conftest.py`:** Storing reusable fixtures in one common file so multiple test modules can access them without importing manually.
5. **Factory Fixtures:** Creating flexible fixtures that can generate customized objects when needed and clean them up after testing.
