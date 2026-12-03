# Python Developer Roadmap

### 10-week guided path — beginner to confident project builder

> **Main goal:** learn Python by building real programs. By the end, you should be able to plan, write, test, debug and explain a moderately sized Python application.

This roadmap is intentionally detailed. You are not expected to memorise every item. Complete the **Core** topics first; treat **Stretch** topics as extra depth when the fundamentals feel comfortable.

---

## At a glance

| Item | Plan |
|---|---|
| Duration | 10 weeks |
| Study days | 6 days per week |
| Daily target | Around 2 hours |
| Weekly target | Around 12 hours |
| Learning loop | Learn → type → predict → practise → build → review |
| Main language | Python |
| Companion language | JavaScript (separate resource path in `resources.md`) |
| Final result | A tested, documented Python capstone project |

**Reality check:** ten weeks at this pace is a structured introduction and foundation, not mastery of every advanced topic. If a checkpoint is difficult, repeat the relevant practice before moving on.

## How to use the checkboxes

- [ ] Not started
- [x] Completed and understood

Only tick a topic when you can explain it and use it in a small example without copying the lesson.

## Weekly study rhythm

| Day | What to do | Suggested time |
|---|---|---:|
| Monday | Learn new concepts; type and annotate examples | 2 hours |
| Tuesday | Rebuild examples from memory; experiment | 2 hours |
| Wednesday | Solve focused exercises | 2 hours |
| Thursday | Apply concepts to a small practical task | 2 hours |
| Friday | Build the weekly mini-project | 2 hours |
| Saturday | Finish project, test, refactor and checkpoint | 2 hours |
| Sunday | Rest or optional light revision | — |

A useful two-hour session: 25 minutes learning, 60 minutes coding, 20 minutes debugging/review, 15 minutes notes. Adjust it when a task needs more time.

---

# Phase 1 — Foundations

## Week 01 — Programming fundamentals and control flow

**Outcome:** write small programs using values, expressions, decisions and repetition.

### Core concepts

- [ ] What a program is; source code, interpreter and terminal
- [ ] Running a `.py` file and using the interactive interpreter
- [ ] Variables as names referring to values
- [ ] Naming conventions and readable code (PEP 8 basics)
- [ ] Built-in types: `int`, `float`, `str`, `bool`, `None`
- [ ] `type()` and `isinstance()`
- [ ] Type conversion and conversion errors
- [ ] Mutable vs immutable values (first introduction)
- [ ] Arithmetic: `+`, `-`, `*`, `/`, `//`, `%`, `**`
- [ ] Comparisons: `==`, `!=`, `<`, `>`, `<=`, `>=`
- [ ] Boolean logic: `and`, `or`, `not`
- [ ] Assignment operators: `+=`, `-=`, `*=`, etc.
- [ ] Membership: `in`, `not in`; identity: `is`, `is not`
- [ ] `input()`, `print()` and f-strings
- [ ] `if`, `elif`, `else` and nested conditions
- [ ] Truthy and falsy values
- [ ] `for`, `while`, `range()`
- [ ] `break`, `continue`, `pass` and nested loops

### Guided practice

- [ ] Predict the result of arithmetic expressions before running them.
- [ ] Convert a string input to an integer or float safely.
- [ ] Check whether a number is positive, negative, zero, even or odd.
- [ ] Print a multiplication table using a loop.
- [ ] Count vowels in a sentence.
- [ ] Validate a score before assigning a grade.

### Mini-projects

- [ ] Four-operation calculator
- [ ] Temperature converter
- [ ] Number guessing game
- [ ] Grade calculator
- [ ] Multiplication-table generator

### Checkpoint

Build a menu-driven calculator that supports addition, subtraction, multiplication and division. It must validate numbers, prevent division by zero, handle an unknown operator and allow repeated calculations.

**You are ready for Week 02 when:** you can write a small loop and conditional program without copying a finished solution.

---

## Week 02 — Functions and data structures

**Outcome:** organise logic into reusable functions and choose suitable containers for data.

### Functions — core

- [ ] Defining and calling functions with `def`
- [ ] Parameters vs arguments
- [ ] Positional and keyword arguments
- [ ] Default parameter values
- [ ] `return` vs `print`
- [ ] Local and global scope
- [ ] Docstrings and readable function names
- [ ] Multiple return values and unpacking
- [ ] `*args` and `**kwargs`
- [ ] Basic recursion

### Data structures — core

- [ ] Lists: create, index, slice and update
- [ ] List methods: `append`, `extend`, `insert`, `remove`, `pop`, `clear`
- [ ] Sorting with `sort()` and `sorted()`
- [ ] List copying, references and nested lists
- [ ] Tuples and unpacking
- [ ] Dictionaries: keys, values and key-value lookup
- [ ] Dictionary methods: `get`, `items`, `keys`, `values`, `update`
- [ ] Nested dictionaries
- [ ] Sets and uniqueness
- [ ] Set union, intersection and difference
- [ ] Choosing list vs tuple vs set vs dictionary

### Pythonic tools — core

- [ ] `enumerate()` and `zip()`
- [ ] List, dictionary and set comprehensions
- [ ] Sorting with a `key` function
- [ ] Lambda expressions for short functions
- [ ] Basic `map()` and `filter()`

### Guided practice

- [ ] Write a function that validates a numeric input.
- [ ] Count word frequency using a dictionary.
- [ ] Remove duplicates while preserving order.
- [ ] Find shared items between two collections.
- [ ] Sort a list of records by age or score.
- [ ] Build a small menu that calls separate functions.

### Mini-projects

- [ ] Contact manager
- [ ] Shopping-list manager
- [ ] Student grade book
- [ ] Word-frequency counter
- [ ] Expense tracker using in-memory data

### Checkpoint

Build a contact manager with add, view, search, edit and delete operations. Keep the data in a suitable structure and put each operation in its own function.

**You are ready for Week 03 when:** you can explain why you chose a list or dictionary and can split a problem into small functions.

---

## Week 03 — Problem solving and program design

**Outcome:** move from isolated syntax exercises to small, understandable programs.

### Core concepts

- [ ] Understand a problem before writing code
- [ ] Identify inputs, outputs and constraints
- [ ] Break a problem into smaller steps
- [ ] Write pseudocode and simple flowcharts
- [ ] Trace code by hand
- [ ] Understand common runtime errors
- [ ] Use guard clauses and early returns
- [ ] Avoid deeply nested conditionals where possible
- [ ] Separate input/output from business logic
- [ ] Validate data at program boundaries
- [ ] Basic algorithm analysis: count operations informally
- [ ] Understand common search and sort ideas at a high level

### Practice challenges

- [ ] FizzBuzz with clear functions
- [ ] Palindrome checker
- [ ] Anagram checker
- [ ] Find the largest and second-largest values
- [ ] Character and word frequency analysis
- [ ] Simple quiz engine
- [ ] Shopping basket totals and discounts
- [ ] Password-strength feedback based on transparent rules

### Project

- [ ] Build a command-line quiz application with question data separated from quiz logic.
- [ ] Track the score and show a final summary.
- [ ] Handle empty or malformed answers.
- [ ] Add a replay option.

### Checkpoint

Take one earlier project and refactor it so that its logic is separated into small functions. Explain the purpose of each function.

---

# Phase 2 — Object-oriented and intermediate Python

## Week 04 — Object-oriented programming

**Outcome:** model related data and behaviour using classes, while learning when simpler functions are better.

### Core concepts

- [ ] What problem OOP is designed to help solve
- [ ] Classes and instances
- [ ] Attributes and methods
- [ ] `self` and `__init__`
- [ ] Instance attributes vs class attributes
- [ ] Encapsulation and public interfaces
- [ ] Naming conventions: public, `_internal`, and `__name_mangled`
- [ ] Properties with `@property`
- [ ] Inheritance and method overriding
- [ ] `super()` and constructor chaining
- [ ] Polymorphism and duck typing
- [ ] Composition (objects containing other objects)
- [ ] Abstract base classes with `abc`
- [ ] `@classmethod` and `@staticmethod`
- [ ] Useful dunder methods: `__str__`, `__repr__`, `__len__`, `__eq__`
- [ ] Dataclasses with `@dataclass`

### Stretch concepts

- [ ] Multiple inheritance and MRO
- [ ] Operator overloading
- [ ] Custom iteration with `__iter__` and `__next__`
- [ ] Class-level design decisions

### Projects

- [ ] Bank account model
- [ ] Library management system
- [ ] Employee directory
- [ ] Inventory manager

### Checkpoint

Build a library system using `Book` and `Library` classes. Use composition where appropriate, validate borrowing/returning, and add tests for invalid operations.

**Important design lesson:** do not force every problem into classes. Use functions and simple data structures when they make the solution clearer.

---

## Week 05 — Files, exceptions and the standard library

**Outcome:** make programs that save information, handle expected problems and use built-in tools.

### Files and paths

- [ ] File paths and current working directory
- [ ] `pathlib.Path`
- [ ] Reading and writing text files
- [ ] Append vs overwrite
- [ ] Context manager with `with open(...)`
- [ ] Text vs binary files (conceptual)
- [ ] CSV with `csv`
- [ ] JSON with `json`
- [ ] Directory creation and file existence checks

### Exceptions

- [ ] Syntax errors vs runtime exceptions
- [ ] Reading tracebacks
- [ ] `try`, `except`, `else`, `finally`
- [ ] Catch specific exceptions
- [ ] Raise exceptions with helpful messages
- [ ] Create custom exception classes
- [ ] EAFP vs LBYL

### Standard library essentials

- [ ] `pathlib`, `os` and `shutil`
- [ ] `datetime` and `time`
- [ ] `random` (for harmless simulations and learning)
- [ ] `statistics` and `math`
- [ ] `collections`: `Counter`, `defaultdict`, `deque`
- [ ] `itertools` introduction
- [ ] `argparse` for command-line arguments
- [ ] `logging` for application logs

### Project

- [ ] Upgrade the contact manager to save and load JSON.
- [ ] Handle a missing file gracefully.
- [ ] Handle malformed JSON with a useful message.
- [ ] Add CSV export.

### Checkpoint

Close and reopen your application. The saved data should still be available. Demonstrate how your program responds when the data file is missing or invalid.

---

## Week 06 — Advanced Python language features

**Outcome:** understand the Python features that appear in libraries and larger codebases.

### Core concepts

- [ ] Functions are objects
- [ ] Passing functions as arguments
- [ ] Returning functions
- [ ] Closures and captured variables
- [ ] Decorators and wrapper functions
- [ ] `functools.wraps`
- [ ] Decorators with arguments (introduction)
- [ ] Iterable vs iterator
- [ ] `iter()` and `next()`
- [ ] Iterator protocol and `StopIteration`
- [ ] Generator functions and `yield`
- [ ] Generator expressions and lazy evaluation
- [ ] Context manager protocol: `__enter__` and `__exit__`
- [ ] `contextlib` introduction
- [ ] Type hints for function inputs and outputs
- [ ] `typing` basics: `list`, `dict`, `Optional` / union types, `Callable`

### Stretch concepts

- [ ] `yield from`
- [ ] `functools.partial`, `lru_cache` and `reduce`
- [ ] `itertools` recipes
- [ ] Properties and descriptors (introduction)
- [ ] `__slots__` (why and when, not memorisation)
- [ ] Metaclasses as a reading topic, not a beginner requirement

### Project

- [ ] Create a tiny utility module with a logging decorator, a retry-style decorator for a harmless function, a generator that yields batches, and a context manager.
- [ ] Add docstrings and type hints.
- [ ] Write tests for normal and invalid inputs.

### Checkpoint

Explain what a decorator receives and returns, how a generator differs from a list, and why a context manager is useful.

---

# Phase 3 — Real-world development

## Week 07 — Modules, environments, Git and code quality

**Outcome:** organise a project so another person can install, run and understand it.

### Project structure

- [ ] Modules and imports
- [ ] Packages and `__init__.py`
- [ ] Absolute and relative imports
- [ ] `if __name__ == "__main__"`
- [ ] Avoiding circular imports
- [ ] Separating configuration, data access and application logic

### Python tooling

- [ ] Create and activate a `venv`
- [ ] Install packages with `python -m pip`
- [ ] Understand dependency versions
- [ ] `requirements.txt` basics
- [ ] `pyproject.toml` introduction
- [ ] Environment variables and `.env` concepts
- [ ] Keep secrets out of source control
- [ ] Debugger and breakpoints in VS Code
- [ ] Logging levels and log files
- [ ] Type hints and static checking introduction
- [ ] Formatting and linting with Ruff

### Git and collaboration

- [ ] `git init`, `status`, `add`, `commit`
- [ ] `log`, `diff`, `restore`
- [ ] Branches and merges
- [ ] `.gitignore`
- [ ] Push to GitHub
- [ ] Write a useful README
- [ ] Understand issues and pull requests

### Checkpoint project

- [ ] Turn one earlier project into a multi-file application.
- [ ] Add a README with setup and usage.
- [ ] Add `.gitignore` and a virtual environment.
- [ ] Add logging and type hints.
- [ ] Commit the work in small, meaningful steps.

---

## Week 08 — HTTP, APIs and backend introduction

**Outcome:** understand how applications communicate and build a small API.

### HTTP and API fundamentals

- [ ] Client and server
- [ ] Request and response
- [ ] HTTP and HTTPS
- [ ] Methods: GET, POST, PUT, PATCH, DELETE
- [ ] Status-code families: 2xx, 3xx, 4xx, 5xx
- [ ] Headers, query parameters and request bodies
- [ ] JSON request and response data
- [ ] REST concepts and resource-oriented URLs

### Consuming APIs

- [ ] Use `urllib` or a library such as `requests` / `httpx`
- [ ] Set timeouts
- [ ] Handle connection errors and HTTP errors
- [ ] Parse JSON safely
- [ ] Understand pagination
- [ ] Read API documentation
- [ ] API keys and bearer-token concepts
- [ ] Store credentials outside source code
- [ ] Respect API terms, rate limits and privacy

### Building APIs

- [ ] What a web framework does
- [ ] FastAPI application and routes
- [ ] Path and query parameters
- [ ] Request body validation with Pydantic
- [ ] Response models
- [ ] Automatic interactive API docs
- [ ] Basic error responses

### Project

- [ ] Build a small API-powered information viewer.
- [ ] Build a tiny FastAPI service with two endpoints.
- [ ] Validate incoming data and return clear responses.

### Checkpoint

Explain the full journey of an HTTP request: client → request → server route → validation/logic → response.

---

## Week 09 — SQL, databases, testing and architecture

**Outcome:** persist data properly and gain confidence that changes do not break existing behaviour.

### SQL and databases

- [ ] What a relational database is
- [ ] Tables, rows, columns and data types
- [ ] Primary keys and foreign keys
- [ ] One-to-one, one-to-many and many-to-many relationships
- [ ] `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`
- [ ] `WHERE`, `ORDER BY`, `LIMIT`
- [ ] Aggregate functions and `GROUP BY`
- [ ] Joins
- [ ] Indexes at a conceptual level
- [ ] SQLite and Python's `sqlite3`
- [ ] Parameterized queries (never build SQL by string concatenation)
- [ ] Transactions and commit/rollback
- [ ] ORM concept and SQLAlchemy introduction

### Testing

- [ ] Why tests matter
- [ ] Assertions
- [ ] Unit tests vs integration tests
- [ ] pytest discovery and test functions
- [ ] Fixtures
- [ ] Parameterized tests
- [ ] Testing exceptions
- [ ] Mocking concept
- [ ] Test edge cases

### Architecture and maintainability

- [ ] Separation of concerns
- [ ] Single Responsibility Principle
- [ ] DRY and KISS (without overengineering)
- [ ] Dependency injection concept
- [ ] Layered architecture
- [ ] Repository pattern introduction
- [ ] Input validation and safe error messages
- [ ] SQL injection prevention through parameterized queries
- [ ] Password hashing concept (never store plain-text passwords)

### Checkpoint

Upgrade your task manager or expense tracker to SQLite. Implement CRUD operations, parameterized queries and automated tests for its core logic.

---

# Phase 4 — Asynchronous programming and integration

## Week 10 — Async Python, performance and AI integration overview

**Outcome:** understand the next steps after core Python and complete a well-scoped capstone.

### Async and concurrency

- [ ] Synchronous vs asynchronous execution
- [ ] Blocking vs non-blocking work
- [ ] I/O-bound vs CPU-bound work
- [ ] `async def` and `await`
- [ ] Event loop concept
- [ ] `asyncio.run()` and `asyncio.sleep()`
- [ ] Tasks and `asyncio.create_task()`
- [ ] `asyncio.gather()`
- [ ] Timeouts and cancellation (introduction)
- [ ] Threading vs multiprocessing (when each is useful)
- [ ] GIL concept and why it is not the whole story

### Performance and professional habits

- [ ] Big O notation basics
- [ ] Avoiding repeated unnecessary work
- [ ] `timeit` and `cProfile` introduction
- [ ] Caching with `functools.lru_cache`
- [ ] Measure before optimising
- [ ] Review dependencies and update them deliberately

### AI integration overview

- [ ] What an LLM is (high-level)
- [ ] Model APIs and official SDKs
- [ ] Prompts and message roles
- [ ] Tokens and context windows
- [ ] Structured outputs
- [ ] Streaming responses
- [ ] Tool/function calling concept
- [ ] Conversation history and context management
- [ ] Embeddings and vector search (conceptual introduction)
- [ ] RAG architecture (conceptual introduction)
- [ ] API keys, privacy, rate limits and cost awareness

### Capstone

Choose one project and make it complete rather than huge:

- [ ] Study tracker
- [ ] Task manager
- [ ] Personal notes manager
- [ ] Inventory manager
- [ ] Small AI document helper (only after understanding file handling and APIs)

### Capstone acceptance checklist

- [ ] The problem and intended user are clearly described.
- [ ] The project has a sensible folder structure.
- [ ] Core logic is separated into functions or classes where appropriate.
- [ ] Input is validated and errors are handled.
- [ ] Data is stored persistently if the project needs it.
- [ ] Important behaviour has automated tests.
- [ ] Logs help diagnose problems without exposing secrets.
- [ ] Dependencies and setup instructions are documented.
- [ ] README includes features, setup, usage and known limitations.
- [ ] You can explain the important parts without reading every line.

---

# JavaScript companion path

Python is the main track in this roadmap. JavaScript is a separate companion language for web development; do not try to learn both languages' advanced topics at the same time.

1. Learn HTML structure and CSS layout first.
2. Learn JavaScript values, variables, operators, conditions, loops and functions.
3. Learn arrays, objects, methods, destructuring and modules.
4. Learn DOM selection, events, forms and browser storage.
5. Learn promises, `async` / `await` and `fetch`.
6. Learn Node.js and npm after browser JavaScript feels comfortable.
7. Build a small interactive website before choosing a framework.

Use the JavaScript section of `resources.md` for a carefully ordered set of tutorials and references.

---

# Final self-assessment

You have a useful foundation when you can:

- [ ] Start a project from an empty folder.
- [ ] Break a problem into manageable functions.
- [ ] Select suitable data structures.
- [ ] Use classes when they improve the design.
- [ ] Read files and persist structured data.
- [ ] Understand and handle common exceptions.
- [ ] Create and use a virtual environment.
- [ ] Use Git and write a useful README.
- [ ] Read an API's documentation and make a request.
- [ ] Store data in SQLite using safe parameterized queries.
- [ ] Write and run tests.
- [ ] Understand the purpose of asynchronous code.
- [ ] Find answers in official documentation.
- [ ] Explain and maintain a project you built.

## Learning rules

1. Learn actively: type, predict, run, change and rebuild.
2. Do not paste a full solution before attempting the problem.
3. Read tracebacks; learn to debug rather than hiding errors.
4. Build small projects and finish them.
5. Keep a `TIL.md` journal.
6. Refactor old projects after learning new techniques.
7. Do not add libraries just because they are popular.
8. Do not rush into frameworks before understanding fundamentals.
9. Ask for help with the smallest reproducible example.
10. Understanding matters more than finishing on a deadline.

**Learn → Practise → Build → Debug → Test → Refactor → Explain.**
