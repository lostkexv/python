# python

<p align="center">
  <img src="https://img.shields.io/badge/python-3.x-8b7cf6?style=flat-square&logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/learning-in%20progress-252525?style=flat-square" alt="Learning in progress" />
  <img src="https://img.shields.io/badge/license-MIT-252525?style=flat-square" alt="MIT License" />
</p>

<p align="center">
  <strong>learn. experiment. build. understand.</strong>
  <br />
  A structured journey through Python and software development.
</p>

---

## navigation

- [about](#about)
- [goals](#goals)
- [repository structure](#repository-structure)
- [learning roadmap](#learning-roadmap)
- [getting started](#getting-started)
- [lessons and practice](#lessons-and-practice)
- [projects](#projects)
- [resources](#resources)
- [progress tracking](#progress-tracking)
- [contributing](#contributing)
- [license](#license)

---

## about

**python** is a personal learning repository documenting my journey from programming fundamentals to building practical software.

This repository is designed to be more than a collection of code snippets. It serves as a structured learning environment where concepts are documented, explored through examples, reinforced with exercises, and applied through projects.

The focus is on understanding the reasoning behind the code rather than memorizing syntax.

Topics gradually move from basic programming concepts to object-oriented programming, advanced Python, APIs, databases, asynchronous programming, testing, and software development.

### what you'll find here

- **Lessons** — Structured explanations of Python concepts.
- **Study notes** — Personal notes, code snippets, and experiments.
- **Examples** — Runnable examples demonstrating individual concepts.
- **Exercises** — Practice problems to reinforce understanding.
- **Projects** — Practical applications of concepts.
- **Resources** — Curated documentation, tutorials, and learning platforms.
- **Progress tracking** — A record of topics studied and concepts to revisit.

---

## goals

The long-term objective is to develop a strong programming foundation and the ability to design, write, debug, and maintain real applications.

| Area | Objective |
|:--|:--|
| Programming fundamentals | Understand core programming principles |
| Python | Become comfortable writing Python applications |
| OOP | Understand classes, objects, inheritance, and composition |
| Problem solving | Improve logical thinking and debugging |
| Software development | Learn project structure and maintainable code |
| APIs | Understand HTTP, requests, and API integration |
| Databases | Work with SQL and persistent data |
| Asynchronous programming | Understand concurrency and async workflows |
| Testing | Write tests and improve code reliability |
| Projects | Apply knowledge to practical applications |

---

## repository structure

The repository is organized into separate directories to keep learning material easy to navigate.

```text
python/
│
├── README.md
├── roadmap.md
├── resources.md
├── STUDY_GUIDE.md
├── PROGRESS.md
├── TIL.md
│
├── lessons/
│   └── python/
│       ├── 01_fundamentals.py
│       ├── 02_control_flow.py
│       ├── 03_functions.py
│       ├── 04_data_structures.py
│       ├── 05_files_and_errors.py
│       ├── 06_oop.py
│       ├── 07_advanced_functions.py
│       ├── 08_modules_and_tooling.py
│       ├── 09_http_and_apis.py
│       ├── 10_sqlite_basics.py
│       ├── 11_asyncio_basics.py
│       └── 12_testing_and_types.py
│
├── study/
│   ├── README.md
│   └── numbered study files
│
├── exercises/
│   └── README.md
│
├── projects/
│   └── README.md
│
├── tests/
│   └── test_lessons.py
│
├── pyproject.toml
└── .gitignore
```

### directory guide

| Directory / file | Purpose |
|:--|:--|
| `lessons/` | Organized Python learning material |
| `study/` | Personal notes and experiments |
| `exercises/` | Practice questions and challenges |
| `projects/` | Practical project development |
| `tests/` | Automated tests |
| `roadmap.md` | Detailed learning roadmap |
| `resources.md` | External learning resources |
| `STUDY_GUIDE.md` | Guidance for studying the material |
| `PROGRESS.md` | Learning progress checklist |
| `TIL.md` | Things learned along the way |
| `pyproject.toml` | Python project configuration |
| `.gitignore` | Files Git should ignore |

---

## learning roadmap

The learning path is divided into stages. Each stage builds on concepts introduced earlier.

### 01 — Python fundamentals

Understanding the language and learning to write basic programs.

- Variables and naming conventions
- Data types
- Type conversion
- Operators and expressions
- Input and output
- Strings and string methods
- Basic debugging

### 02 — Control flow

Learning how programs make decisions and repeat operations.

- Conditional statements
- `if`, `elif`, and `else`
- Comparison and logical operators
- `for` loops
- `while` loops
- `break`, `continue`, and `pass`
- Nested loops

### 03 — Functions

Writing reusable and organized code.

- Defining and calling functions
- Parameters and arguments
- Return values
- Default arguments
- Keyword arguments
- Scope and namespaces
- Lambda functions
- Recursion
- Decorators

### 04 — Data structures

Understanding how to store and manipulate information.

- Lists
- Tuples
- Sets
- Dictionaries
- Indexing and slicing
- Comprehensions
- Nested data structures
- Iteration and unpacking

### 05 — Files and error handling

Learning how applications interact with files and handle unexpected situations.

- Reading and writing files
- File modes
- Context managers
- Exception handling
- `try`, `except`, `else`, and `finally`
- Raising exceptions
- Working with JSON

### 06 — Object-oriented programming

Learning how to organize larger applications using objects and classes.

- Classes and objects
- Constructors and `__init__`
- Instance attributes
- Class attributes
- Instance methods
- Class methods
- Static methods
- Encapsulation
- Inheritance
- Polymorphism
- Composition
- Special methods

### 07 — Advanced Python

Exploring language features that help write expressive and maintainable programs.

- Iterators and iterables
- Generators and `yield`
- Closures
- Decorators in depth
- Context managers
- Type hints
- Dataclasses
- Properties
- Advanced comprehensions

### 08 — Modules and development tools

Learning how to structure and manage real Python projects.

- Imports and modules
- Packages
- Virtual environments
- Installing dependencies with `pip`
- Project organization
- Environment variables
- Logging
- Git and GitHub
- Code formatting and linting

### 09 — HTTP and APIs

Understanding how Python applications communicate with external services.

- HTTP fundamentals
- Requests and responses
- HTTP methods
- Status codes
- Headers and parameters
- JSON APIs
- API authentication concepts
- Working with external APIs

### 10 — Databases

Learning how to store and retrieve persistent application data.

- Database fundamentals
- SQL basics
- Tables and relationships
- CRUD operations
- SQLite
- Queries and filtering
- Parameterized queries
- Database connections

### 11 — Asynchronous programming

Understanding how Python handles concurrent operations.

- Synchronous vs asynchronous execution
- `async` and `await`
- Coroutines
- Event loops
- Tasks
- `asyncio`
- Concurrent I/O operations

### 12 — Testing and code quality

Learning how to make applications more reliable.

- Unit testing
- Assertions
- Test organization
- `pytest`
- Type checking
- Debugging
- Code quality
- Maintainability

For the expanded roadmap, see **[roadmap.md](roadmap.md)**.

---

## getting started

### requirements

- Python 3.x
- A code editor such as Visual Studio Code
- Git
- Basic command-line familiarity

### clone the repository

```bash
git clone https://github.com/lostkexv/python.git
```

Move into the project directory:

```bash
cd python
```

### create a virtual environment

Windows:

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### install development dependencies

If you want to run the project's tests and development tools:

```bash
python -m pip install -e ".[dev]"
```

### run a lesson

For example:

```bash
python lessons/python/01_fundamentals.py
```

You can run other lesson files in the same way.

---

## lessons and practice

The lessons are intended to be studied in sequence.

A recommended approach:

1. Read the explanation and understand the concept.
2. Run the example code.
3. Experiment by changing values and logic.
4. Try writing the example again without looking.
5. Complete related exercises.
6. Revisit anything that remains unclear.

The objective is not to finish lessons as quickly as possible. It is to understand what the code does and why it works.

---

## projects

Projects are where concepts become practical skills.

The project section is intended to grow as more topics are covered.

Some planned project directions:

| Level | Project ideas |
|:--|:--|
| Beginner | Calculator, number guessing game, quiz application |
| Beginner+ | Contact book, expense tracker, file organizer |
| Intermediate | REST API client, weather application, task manager |
| Intermediate+ | Discord bot, database-backed application |
| Advanced | Larger applications with APIs, databases, testing, and async workflows |

Projects will be added as the required concepts are learned.

---

## resources

A separate resource library contains documentation, tutorials, references, and useful platforms.

### Python

- [Official Python documentation](https://docs.python.org/3/)
- [The Python Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python](https://realpython.com/)
- [Python Packaging User Guide](https://packaging.python.org/)

### JavaScript and web development

- [MDN Web Docs](https://developer.mozilla.org/)
- [JavaScript.info](https://javascript.info/)
- [The Odin Project](https://www.theodinproject.com/)
- [Node.js documentation](https://nodejs.org/docs/)

For the full collection, visit **[resources.md](resources.md)**.

---

## progress tracking

Learning is an ongoing process, so this repository includes dedicated files for tracking progress.

| File | What it tracks |
|:--|:--|
| `PROGRESS.md` | Topics studied and remaining |
| `TIL.md` | Small discoveries and useful concepts |
| `STUDY_GUIDE.md` | How to approach the learning material |
| `roadmap.md` | Long-term learning direction |

These files are updated as the repository develops.

---

## learning philosophy

```text
learn
  ↓
understand
  ↓
practise
  ↓
experiment
  ↓
build
  ↓
debug
  ↓
improve
  ↺
```

A programming language is not learned by reading alone.

Write code. Make mistakes. Investigate errors. Try different approaches. Build things that interest you.

Consistency matters more than speed.

---

## contributing

This is primarily a personal learning repository, but suggestions, corrections, and useful learning resources are welcome.

If you find an issue or have an improvement in mind, feel free to open an issue or submit a pull request.

---

## license

This repository is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  <sub>built with curiosity, patience, and python.</sub>
  <br />
  <sub>maintained by <a href="https://github.com/lostkexv">lostkexv</a></sub>
</p>
