#!/usr/bin/env python3
"""
Visual Parser — watch Python's execution pipeline stage by stage.

    source.py -> lexer/parser -> AST -> bytecode -> Python VM -> objects

Requires Python 3.6+ (uses f-strings). If `python` resolves to Python 2 on
your machine, run with `python3` explicitly:

    python3 visual_parser.py            # runs the built-in demo snippet
    python3 visual_parser.py myfile.py  # runs a file of your own
"""
import ast
import dis
import io
import sys
import tokenize

DEMO_SOURCE = '''\
def add(a, b):
    return a + b

result = add(2, 3)
print(result)
'''


def section(title):
    bar = "=" * 60
    print(f"\n{bar}\n{title}\n{bar}")


# ── Stage 1: lexer — source text -> tokens ──────────────────────────────────
def show_tokens(source):
    section("STAGE 1: TOKENS  (lexer)")
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    for tok in tokens:
        if tok.type in (tokenize.NEWLINE, tokenize.NL, tokenize.ENDMARKER, tokenize.ENCODING):
            continue
        kind = tokenize.tok_name[tok.type]
        print(f"  {kind:<12} {tok.string!r}")


# ── Stage 2: parser — tokens -> AST ──────────────────────────────────────────
def describe_node(node):
    fields = []
    for name, value in ast.iter_fields(node):
        is_node = isinstance(value, ast.AST)
        is_node_list = isinstance(value, list) and value and isinstance(value[0], ast.AST)
        if is_node or is_node_list:
            continue
        if value in (None, [], ""):
            continue
        fields.append(f"{name}={value!r}")
    label = type(node).__name__
    return f"{label}({', '.join(fields)})" if fields else label


def print_ast_tree(node, prefix="", is_last=True, is_root=True):
    if is_root:
        print(f"  {describe_node(node)}")
    children = list(ast.iter_child_nodes(node))
    branch_prefix = prefix + ("    " if is_last else "│   ")
    for i, child in enumerate(children):
        last = i == len(children) - 1
        connector = "└── " if last else "├── "
        print(f"  {branch_prefix}{connector}{describe_node(child)}")
        print_ast_tree(child, branch_prefix, last, is_root=False)


def show_ast(tree):
    section("STAGE 2: AST  (parser)")
    print_ast_tree(tree)


# ── Stage 3: compiler — AST -> bytecode ──────────────────────────────────────
def show_bytecode(code_obj):
    section("STAGE 3: BYTECODE  (compiler)")
    dis.dis(code_obj)


# ── Stage 4: the Python Virtual Machine — bytecode -> line-by-line execution ─
def show_execution(code_obj, exec_globals):
    section("STAGE 4: EXECUTION  (Python Virtual Machine)")

    def trace_lines(frame, event, arg):
        if event == "line" and frame.f_code is code_obj:
            print(f"  running line {frame.f_lineno}")
        return trace_lines

    sys.settrace(trace_lines)
    try:
        exec(code_obj, exec_globals)
    finally:
        sys.settrace(None)


# ── Stage 5: the result — objects left behind in memory ─────────────────────
def show_objects(exec_globals):
    section("STAGE 5: OBJECTS  (what the VM produced)")
    for name, value in exec_globals.items():
        if name.startswith("__"):
            continue
        print(f"  {name:<10} = {value!r}   (type={type(value).__name__}, id={id(value)})")


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            source = f.read()
    else:
        source = DEMO_SOURCE
        print("(no file given — running the built-in demo snippet)")

    print("\nSOURCE:\n" + source)

    show_tokens(source)
    tree = ast.parse(source)
    show_ast(tree)

    code_obj = compile(tree, filename="<source>", mode="exec")
    show_bytecode(code_obj)

    exec_globals = {"__builtins__": __builtins__}
    show_execution(code_obj, exec_globals)
    show_objects(exec_globals)


if __name__ == "__main__":
    main()
