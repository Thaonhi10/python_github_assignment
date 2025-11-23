# This program calculates estimated weekly study hours.
print("Welcome to my Python program!")  # Welcome message
# Ask user for daily study hours
hours = input("How many hours did you study today? ")
# Convert input safely
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
# Calculate weekly hours
weekly_hours = hours * 7
# Display result
print(f"You are on track to study {weekly_hours} hours this week.")
