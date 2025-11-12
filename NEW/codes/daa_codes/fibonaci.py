#Iterative (non-recursive) approach:
#Time Complexity: O(n)
#Space Complexity: O(1)

#Recursive approach (without optimization):
#Time Complexity: O(2^n)
#Space Complexity: O(n)*/
# Fibonacci Series Program (Recursive and Iterative)

# Recursive method
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

# Iterative method
def fib_iterative(n):
    a, b = 0, 1
    print(a, b, end=" ")
    for i in range(2, n):
        c = a + b
        print(c, end=" ")
        a, b = b, c

# Main part
num = int(input("Enter how many Fibonacci numbers you want: "))

if num <= 0:
    print("Please enter a positive number")
else:
    print("\nFibonacci Series using Recursion:")
    for i in range(num):
        print(fib_recursive(i), end=" ")

    print("\n\nFibonacci Series using Iteration:")
    fib_iterative(num)

