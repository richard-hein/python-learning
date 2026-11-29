# Lesson 4 — Mutability and References

## Common immutable types
`int`, `float`, `str`, `bool`, and tuples (their structure cannot be changed).

## Common mutable types
`list`, `dict`, `set`, and most custom objects.

## References and copying
- `second = first` does not copy an object; both names refer to the same object.
- `some_list.copy()` creates a shallow copy: a new outer list, but nested objects remain shared.
- `copy.deepcopy(value)` recursively copies nested objects.

Python passes object references by assignment. A function can mutate a mutable object passed to it, and the caller can observe that mutation.
