# Day 1 — Python Environment + Execution Model

## Objective

Understand your Python environment and what actually happens when Python executes a program.

> **Check this first.** On some machines `python` still resolves to Python 2
> (e.g. via a pyenv global set to 2.7, with Python 3 only installed outside
> pyenv). Every script in this folder needs Python 3.6+. Run
> `python --version` and `python3 --version` and compare — if `python` prints
> a `2.x`, use `python3` explicitly for every command below and when running
> the scripts.

## Commands

```bash
python3 --version
python3 -c "import sys; print(sys.version)"
python3 -c "import sys; print(sys.executable)"
python3 -m pip --version

python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
```

## Deep concept

```
source.py
   ↓
lexer/parser
   ↓
AST
   ↓
bytecode
   ↓
Python virtual machine
   ↓
objects
```

CPython reads your source text, tokenizes it (lexer), builds an Abstract
Syntax Tree from those tokens (parser), compiles the AST into bytecode, and
then the Python Virtual Machine executes that bytecode one instruction at a
time — creating and mutating Python objects until the program finishes.

Don't memorize the diagram. Be able to explain it in your own words.

## Files

- `hello.py` — smallest possible program.
- `inspect_runtime.py` — prints Python version, executable path, platform,
  implementation, and current working directory.
- `visual_parser.py` — a from-scratch, stdlib-only tool that runs any script
  through every stage of the diagram above and prints each one:
  tokens → AST tree → bytecode → line-by-line VM execution → resulting objects.

  ```bash
  python3 visual_parser.py                # built-in demo snippet
  python3 visual_parser.py hello.py       # any script of your own
  ```

## Interview questions

1. Python interpreter vs CPython?
2. Is Python interpreted or compiled?
3. What is bytecode?
4. What is the Python virtual machine?
5. What happens when you run `python app.py`?

(Answers + more are tracked in the roadmap app under Day 1 → Interview Prep.)
