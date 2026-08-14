import os
import sys

def add_numbers(a,b):
    result = a+b
    x = 10  # unused variable
    return result

def greet(name):
    print("Hello, " + name)
    print("Hello, " + name)  # duplicate line

def divide(a, b):
    return a/b  # no zero division check
