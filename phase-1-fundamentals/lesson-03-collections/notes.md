# Lesson 3 — Collections

| Collection | Ordered | Mutable | Main use |
|---|---:|---:|---|
| `list` | Yes | Yes | Changeable sequence |
| `tuple` | Yes | No (structure) | Fixed sequence |
| `set` | No guaranteed positional order | Yes | Unique values |
| `dict` | Insertion-ordered | Yes | Key-value mapping |

- `dict[key]` raises `KeyError` when the key is absent.
- `dict.get(key)` returns `None` by default when absent; a second argument supplies a default.
- List comprehension: `[expression for item in iterable if condition]`.
- To extract names, use `item["name"]`; using `item` itself returns the whole dictionary.
- A tuple is immutable, but a mutable object stored inside it can still be mutated.
