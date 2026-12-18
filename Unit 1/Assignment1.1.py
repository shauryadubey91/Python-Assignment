# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 1
# Question Number: 1.1
# Program Name:  Menu-Driven Number Theory & Pattern Suite

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check & Prime Factors")
    print("2. Armstrong & Palindrome")
    print("3. GCD & LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a number: "))

        if n > 1:
            prime = True
            factors = []

            for i in range(2, n + 1):
                if n % i == 0:
                    factors.append(i)

            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            print("Prime Number:", prime)
            print("Prime Factors:", factors)

        else:
            print("Enter a number greater than 1")

    elif choice == 2:
        n = int(input("Enter a number: "))

        # Armstrong check
        temp = n
        total = 0
        power = len(str(n))

        while temp > 0:
            digit = temp % 10
            total += digit ** power
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

        # Palindrome check
        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while b != 0:
            a, b = b, a % b

        gcd = abs(a)

        if gcd != 0:
            lcm = abs(x * y) // gcd
        else:
            lcm = 0

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        print("Program Exited!")
        break

    else:
        pass
        print("Invalid choice! Try again.")