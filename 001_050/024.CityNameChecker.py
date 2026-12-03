# City Name Checker

# ask the user to enter the name of a city.
city = input("Enter the name of a city: ")

# check if the city name starts with holy.
if city.strip().lower().startswith("holy"):
    print("The city name starts with holy.")
else:
    print("The city name is not holy.")
    