# Non-recursive method

def fibonacci_non_recursive(n):
    a=0
    b=1
    print("Non-Recursive Fibonacci Series : ")

    for i in range(n):
        print(a,end=" ")
        c=a+b
        a=b
        b=c
    print()


# Recursive Method

def fibonacci_recursive(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci_recursive(n-1)+fibonacci_recursive(n-2)

# Main program
print("FIBONACCI NUMBER PROGRAM")
print("-------------------------")

n=int(input("Enter the number of terms : "))

if n<=0:
    print("Please enter a positive number!")
else:
    # Non-recursive method
    fibonacci_non_recursive(n)

    # Recursive method
    print("Recursive Fibonacci  Series : ")
    for i in range(n):
        print(fibonacci_recursive(i),end=" ")

    print()
# Complexity Analysis
print("\n====== Complexity Analysis ======")
print("Non-Recursive Time Complexity : O(n)")
print("Non-Recursive Space Complexity : O(1)")
print("Recursive Time Complexity : O(2^n)")
print("Recursive Space Complexity : O(n)")







# Q1 Write a program to calculate Fibonacci numbers using recursive and non-recursive (iterative) methods and analyze their time and space complexity.
# INPUT :--
# Program to calculate Fibonacci numbers
# using Recursive and Non-Recursive methods

# Non-Recursive Fibonacci Function
def fibonacci_non_recursive(n):
    a = 0
    b = 1

    print("Non-Recursive Fibonacci Series:")
    
    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

    print()


# Recursive Fibonacci Function
def fibonacci_recursive(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Main Program
print("FIBONACCI NUMBER PROGRAM")
print("------------------------")

n = int(input("Enter the number of terms: "))

if n <= 0:
    print("Please enter a positive number.")
else:
    # Non-Recursive Method
    fibonacci_non_recursive(n)

    # Recursive Method
    print("Recursive Fibonacci Series:")

    for i in range(n):
        print(fibonacci_recursive(i), end=" ")

    print()

    # Complexity Analysis
    print("\nComplexity Analysis:")
    print("Non-Recursive Time Complexity: O(n)")
    print("Non-Recursive Space Complexity: O(1)")
    print("Recursive Time Complexity: O(2^n)")
    print("Recursive Space Complexity: O(n)")



# OUTPUT:--
# FIBONACCI NUMBER PROGRAM
# ------------------------
# Enter the number of terms: 10
# Non-Recursive Fibonacci Series:
# 0 1 1 2 3 5 8 13 21 34

# Recursive Fibonacci Series:
# 0 1 1 2 3 5 8 13 21 34




# Complexity Analysis:
# Non-Recursive Time Complexity: O(n)
# Non-Recursive Space Complexity: O(1)
# Recursive Time Complexity: O(2^n)
# Recursive Space Complexity: O(n)