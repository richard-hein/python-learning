# Lesson 5 — Unpacking and enumerate

- `a, b = [10, 20]` unpacks iterable values into variables.
- `first, *middle, last = values` captures the remaining values in a list named `middle`.
- `enumerate(iterable)` yields `(index, value)` pairs; the index starts at zero by default.
- `for index, value in enumerate(values):` is a common Python pattern.
- Unpacking a dictionary directly iterates over its keys.
- `{**first_dict, **second_dict}` creates a merged dictionary; duplicate keys from the later dictionary take precedence.
