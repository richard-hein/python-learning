# Lesson 6 — Exception Handling

| Python | Java equivalent |
|---|---|
| `try` | `try` |
| `except` | `catch` |
| `raise` | `throw` |
| `finally` | `finally` |

- `ValueError`: an argument has an appropriate general type but an unacceptable value.
- `ZeroDivisionError`: division by zero.
- `except SomeError as error` captures the exception object.
- `else` runs only if the `try` suite completes without an exception.
- `finally` runs whether an exception occurred or not (subject to process termination).
- Unlike Java, Python does not require checked exceptions to be declared in method signatures.
