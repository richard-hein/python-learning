# Lesson 12: Iterators, Generators and Decorators

## 1. Iterables vs Iterators

An iterable is an object that can provide an iterator.

Examples:

- list
- tuple
- dictionary
- set
- string

An iterator produces values one at a time and remembers its current position.

```python
products = ["Keyboard", "Mouse", "Monitor"]

iterator = iter(products)

print(next(iterator))
print(next(iterator))
```

Important functions:

- `iter()` obtains an iterator.
- `next()` retrieves the next item.
- `StopIteration` indicates that there are no more items.

A `for` loop automatically handles the iterator protocol.

## 2. Generators

A generator is a convenient way to create an iterator.

Use `yield` to produce values one at a time.

```python
def generate_product_ids():
    yield 101
    yield 102
    yield 103
```

Calling a generator function returns a generator object. Its execution begins when values are requested.

### Yield vs Return

- `return` returns a value and ends the function.
- `yield` produces a value and pauses execution.
- A generator can resume from where it paused.

## 3. Lazy Evaluation

Lazy evaluation means values are produced only when needed.

Generators are useful for:

- Processing large datasets.
- Reading large files.
- Streaming data.
- Processing database records incrementally.

They can reduce memory consumption because the entire result does not need to be stored at once.

## 4. Generator Expressions

A generator expression creates a generator using compact syntax.

```python
numbers = (number for number in range(1, 100))
```

Compare:

```python
numbers_list = [number for number in range(1, 100)]
numbers_generator = (number for number in range(1, 100))
```

- `[]` creates a list.
- `()` creates a generator expression.

## 5. Decorators

A decorator adds reusable behavior to an existing function without changing its original implementation.

```python
def my_decorator(func):
    def wrapper():
        print("Before execution")
        func()
        print("After execution")

    return wrapper
```

Using decorator syntax:

```python
@my_decorator
def say_hello():
    print("Hello!")
```

This is equivalent to:

```python
say_hello = my_decorator(say_hello)
```

## 6. Reusable Decorators

Use `*args` and `**kwargs` to support different function arguments.

Use `functools.wraps` to preserve the original function's metadata.

```python
from functools import wraps

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting")
        result = func(*args, **kwargs)
        print("Finished")
        return result

    return wrapper
```

Common backend applications:

- Logging
- Execution timing
- Authentication
- Authorization
- Caching
- Rate limiting

FastAPI also uses decorators to register API endpoints.

## Key Takeaways

1. Iterables can provide iterators.
2. Iterators produce values using `next()`.
3. Generators use `yield` to produce values lazily.
4. Generator expressions are a compact way to create generators.
5. Decorators wrap functions to add reusable behavior.
6. `*args` and `**kwargs` allow flexible function arguments.
7. `functools.wraps` preserves function metadata.
