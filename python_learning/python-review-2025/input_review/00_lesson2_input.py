# Goal: show how input works, type conversion, and basic math output.


print("Welcome! We'll do some math.\n")

#get user name
name = input("Whats your name?")
#this is input always a string
print(f"Hi, {name}! Lets do some math.\n")
#this is output
birthday = input(" Whats your Birthday?")
print(f"{birthday}, Happy brithday!")
#Ask for your birthday
favfood = input(" Whats your favorite food?")
print(f"oh {favfood}, I love that food!")
#Ask favorite food
num1 =input( "Whats your favorite number?")
print(f"oh {num1}, My favorite number is 67.")
num2 =input( "Whats your lucky number?")
print(f"oh {num2}?, My lucky number is 6.")


#ask for 2 numbers
# Get two numbers from the user and ask for their name to personalize the experience
















# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings