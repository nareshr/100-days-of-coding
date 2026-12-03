"""
This is the example of python is compile and interpreter language. 
It is also called as interpreted language because it is not compiled into machine language before execution. 
Instead, it is executed line by line by the Python interpreter. This allows for rapid development and
testing of code, as changes can be made and tested immediately without the need for a separate compilation step.
"""


bad_syntax = "print('start')\nx=(1 +"
runtime_bug = "print('start')\nprint(1 / 0)"

try:
    compile(bad_syntax, "job.py", "exec")
except SyntaxError as e:
    print(f"SyntaxError: {e} nothing ran")


try:
    exec(compile(runtime_bug, "job.py", "exec"))
except ZeroDivisionError as e:
    print(f"RuntimeError: {e} after start")


