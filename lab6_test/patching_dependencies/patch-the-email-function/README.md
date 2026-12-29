Software components that send emails, SMS messages, or push notifications communicate with external services through network connections. Running these operations during unit tests can cause several problems:

1. Tests may send unwanted messages to real users.
2. Tests may fail or get stuck if there is no internet connection or the mail server is unavailable.
3. Tests may run much slower because of network connections, DNS lookups, and server timeouts.

Using `unittest.mock.patch` with a `with` statement (the context manager approach) allows tests to temporarily replace network-related functions where they are called. This keeps tests isolated, fast, and safe to run without an internet connection.
