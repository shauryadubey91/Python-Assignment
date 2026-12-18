# Name: SAURYA DUBEY
# Roll Number: RU-25-11318
# Unit: 2
# Question Number: 2.3
# Program Name:  Fault-Tolerant Scientific Calculator & Logger


import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculator():

    while True:

        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Tangent")
        print("11. View History")
        print("12. Exit")

        try:

            choice = int(input("Enter choice: "))

            if choice == 12:
                print("Calculator Closed!")
                break

            if choice == 11:
                print("\nCalculation History:")
                for item in history:
                    print(item)
                continue

            if choice not in range(1, 11):
                raise ValueError("Invalid Choice!")

            if choice in [1, 2, 3, 4, 5]:

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = a + b

                elif choice == 2:
                    result = a - b

                elif choice == 3:
                    result = a * b

                elif choice == 4:
                    result = a / b

                elif choice == 5:
                    result = a ** b

            else:

                a = float(input("Enter number: "))

                if choice == 6:

                    if a < 0:
                        raise NegativeSqrtError(
                            "Negative square root not allowed!"
                        )

                    result = math.sqrt(a)

                elif choice == 7:
                    result = math.log(a)

                elif choice == 8:
                    result = math.sin(math.radians(a))

                elif choice == 9:
                    result = math.cos(math.radians(a))

                elif choice == 10:
                    result = math.tan(math.radians(a))

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except ValueError as e:
            print("Value Error:", e)

        except OverflowError:
            print("Error: Number too large!")

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        except Exception as e:
            print("Error:", e)

        else:
            print("Result:", result)
            history.append((choice, result))

        finally:
            print("Calculator Operation Completed!")
            print("Total Valid Operations:", len(history))


calculator()