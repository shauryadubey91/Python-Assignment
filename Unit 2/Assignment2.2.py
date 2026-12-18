# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 2
# Question Number: 2.2
# Program Name:  Functional Data Pipeline & Recursive Toolkit


# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# Recursive List Sum
def recursive_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + recursive_sum(lst[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, target, low, mid-1)

    else:
        return binary_search(arr, target, mid+1, high)


# Default Arguments
def greet(name="Student"):
    print("Welcome", name)


# Keyword Arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)


# Local and Global Scope
count = 0

def operation():
    global count
    count += 1
    local_variable = 100
    print("Local Variable:", local_variable)


# Main Program
while True:

    print("\n===== FUNCTION TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Map and Filter")
    print("6. Default and Keyword Arguments")
    print("7. Scope Demonstration")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        n = int(input("Enter number: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "2":

        n = int(input("Enter number: "))

        if n < 0:
            print("Factorial not possible!")
        else:
            print("Factorial:", factorial(n))

    elif choice == "3":

        lst = list(map(int, input("Enter numbers: ").split()))

        print("Sum:", recursive_sum(lst))

    elif choice == "4":

        arr = sorted(list(map(int, input("Enter sorted numbers: ").split())))

        target = int(input("Enter search element: "))

        result = binary_search(arr, target, 0, len(arr)-1)

        print("Element Index:", result)

    elif choice == "5":

        numbers = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        positive = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, positive))

        # Square numbers using map
        squared = list(map(lambda x: x ** 2, even))

        # 10% Discount
        discounted = list(map(lambda x: x * 0.90, positive))

        print("Positive Numbers:", positive)
        print("Even Numbers:", even)
        print("Squared Numbers:", squared)
        print("Discounted Numbers:", discounted)

    elif choice == "6":

        name = input("Enter name: ")

        greet(name)

        student(age=20, name=name)

    elif choice == "7":

        operation()
        print("Global Count:", count)

    elif choice == "8":
        print("Program Exited!")
        break

    else:
        print("Invalid Choice!")