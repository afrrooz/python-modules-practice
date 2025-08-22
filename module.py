#module.py
import math_utils as mu
from math_utils import add, subtract, multiply, divide, factorial

if __name__ == "__main__":

    print(f"Addition Result:", mu.add(5, 3))
    print("Subtraction Result:", subtract(10, 4)) 
    print(f"Multiplication Result: {multiply(7,6)}")
    print(f"Division Result: {divide(20,4)}")
    print(f"Factorial Result: {factorial(5)}")