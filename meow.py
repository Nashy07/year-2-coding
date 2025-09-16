#Basic input and Output in Python

#Output using print()
print("Hello, Welcome to Python")
#Asking for user input ()
name = input("What is your name?")
age = input("How old are you?")
#Display the collected input
print("Hello, " + name + "! You are " + age + "years old.")
#Using formatted strings (f-string)
print(f"Nice to meet you {name}. You will be {int(age)+1} next year")
print(f"You were {int(age)-10}, 10 years ago")
#Asking for a number and doing a calculation
number = input("Enter a number: ")
double = float(number) * 2
print(f"Twice your number is {double}")

#-----------------------------------------------------------------------

#string to integer and float conversion

#ask the user to enter a number
number_str = print("Enter a number")
#convert string to integer
number_int = int(number_str)
print(f"(You entered the number {number_int}, Which is an integer.")
#ask the user to enter a decimal number
decimal_str = input("Enter a decimal number: ")
#convert string to float
decimal_float = float(decimal_str)
print(f"(You entered a number {decimal_float}, which is a float.")
#do a simple calculation with both
total = number_int + decimal_float
print(f"The total of both number is: {total}")


