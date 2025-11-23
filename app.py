print("Welcome to my Python program!")
# Ask user for study hours
hours = input("How many hours did you study today? ")
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()