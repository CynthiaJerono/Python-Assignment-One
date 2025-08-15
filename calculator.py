print("Welcome to Easy-Peasy Calculator!")

# Get numbers
first = float(input("First number: "))
second = float(input("Second number: "))


# Ask what to do
print("Choose:")
print("1 for Add (+)")
print("2 for Subtract (-)")
print("3 for Multiply (×)")
print("4 for Divide (÷)")
print("5 for modlus (%)")
print("6 for exponientiation (**)")
print("7 for floor division (//)")
print("8 for square root (√)")
print("9 for float division (/)")



choice = input("Your choice (1-4): ")

# Do the math based on choice
if choice == "1":
    answer = first + second
    print(f"{first} + {second} = {answer}")

if choice == "2":
    answer = first - second
    print(f"{first} - {second} = {answer}")

if choice == "3":
    answer = first * second
    print(f"{first} × {second} = {answer}")

if choice == "4":
    if second == 0:
        print("Oops! Can't divide by zero!")
    else:
        answer = first / second
        print(f"{first} ÷ {second} = {answer}")
