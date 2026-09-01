#!/usr/bin/env python3
import os
import platform
import sys


def main():
    print(f"Python version : {sys.version}")
    print(f"Executable     : {sys.executable}")
    print(f"Platform       : {sys.platform}")
    print(f"Implementation : {platform.python_implementation()}")
    print(f"Working dir    : {os.getcwd()}")


if __name__ == "__main__":
    main()
