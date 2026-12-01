#!/usr/bin/env python3
print("Hello, Python!")

def example():
    """This is the Test function to check the Def is actually creating variable whose value is the fuction's instruction"""
    print("Testing example for Def")
    return example

alias = example()  
print(alias.__doc__)  # This will print the docstring of the example function
alias()  # This will call the example function and print "Testing example for Def"