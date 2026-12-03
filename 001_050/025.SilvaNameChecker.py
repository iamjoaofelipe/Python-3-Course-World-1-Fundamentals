# silva name checker.

# ask the user to enter their full name.
name = input("Enter your full name: ").strip()

# check if the name has the word silva.
if "silva" in name.casefold().split():
    print("Your name has Silva.")
else:
    print("Your name does not have Silva.")
        