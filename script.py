# Validates if numbers are proper floats
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That's not a number bruh are you slow? Try again..")

# Validates operator
def check_op(prompt):
    while True:
        op = input(prompt).strip()
        if op in ("+", "-", "*", "/", "^"):
            return op
        print("Invalid operator. Please enter one of: + - * / ^")

# Asks user if want to another calculation
def ask_continue(prompt="Do you want to do another calculation? (y/n) "):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "n"):
            return ans == "y"
        print("Please type 'y' for yes or 'n' for no.")

# Input function for numbers and operators
def input_fn():
    num1 = get_float("\nWhat's the first number? ")
    num2 = get_float("\nWhat's the second number? ")
    
    operator = check_op("\nWhatchu wanna do?? +, -, *, /, ^ ")
    return num1, num2, operator

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2

def power(num1, num2):
    return num1 ** num2

def main():
    print("hey, im a calc (short for calculator)")

    while True:
        num1, num2, operator = input_fn()
        
        # If the user chose division, ensure neither number is 0
        if operator == "/":
            while num1 == 0 or num2 == 0:
                print("Bruh aint no way you just tried to divide with zero 😂😂😂 try again")
                num1 = get_float("\nWhat's the first number? ")
                num2 = get_float("\nWhat's the second number? ")

        if operator == "+":
            print(f"Ight your sum is: {add(num1, num2)}")

        elif operator == "-":
            print(f"Ok so the difference is: {subtract(num1, num2)}")

        elif operator == "*":
            print(f"Bet, the product is: {multiply(num1, num2)}")
        
        elif operator == "/":
            print(f"Mmm, your quotient is: {divide(num1, num2)}")
        
        else:
            print(f"Alrighty, your number to the power is: {power(num1, num2)}")

        # If user doesn't want to do another calculation
        if not ask_continue():
            print("Aight peace ✌️")
            break


if __name__ == "__main__":
    main()