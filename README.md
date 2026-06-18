# Random Password Generator

A secure command-line Random Password Generator written in Python that produces highly secure credentials based on user input length. It adheres to modern security standards (like NIST 2024 updates) and uses cryptographically secure randomness.

## Features

- **Standard Library Integration**: Utilizes Python's built-in `string` module to pool letters, digits, and punctuation symbols.
- **Cryptographic Security**: Employs the `secrets` module (`secrets.choice`) for true randomness, instead of the insecure pseudo-random `random` module.
- **Defensive Input Validation**: Catches `ValueError` to handle non-integer input values gracefully.
- **Modern Security Compliance**: Enforces a minimum length of 15 characters, aligning with modern security policies focusing on password length over complex forcing rules.
- **Optimized Memory Usage**: Uses the `.join()` method to build the final string in linear time $O(N)$ and minimizes redundant operations.
