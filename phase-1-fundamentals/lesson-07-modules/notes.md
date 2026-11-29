# Lesson 7 — Modules, Packages, and Imports

- A Python module is a `.py` file.
- A package groups related modules in directories.
- `import inventory` imports the module; call `inventory.function_name()`.
- `from inventory import function_name` imports a selected name directly.
- `import inventory as inv` gives the module an alias.
- `__init__.py` is commonly used in package directories. It may be empty; modern Python also supports namespace packages without it.
- Keep related functionality together to improve readability, maintainability, reuse, and testability.

## Java connection
Python modules and packages are conceptually comparable to Java source files and package organization, but the language import and runtime systems are not identical.
