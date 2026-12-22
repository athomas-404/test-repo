import sys

minimum_age = {
    "Alberta": 14,
    "British Columbia": 16,
    "Manitoba": 16,
    "New Brunswick": 16,
    "Newfoundland and Labrador": 16,
    "Nova Scotia": 16,
    "Ontario": 16,
    "Prince Edward Island": 16,
    "Quebec": 16,
    "Saskatchewan": 15,
    "Northwest Territories": 15,
    "Yukon": 15,
    "Nunavut": 15,
}

# Match names regardless of capitalization
locations = {name.casefold(): name for name in minimum_age}

province_input = input("What province or territory do you live in? ").strip()
province = locations.get(province_input.casefold())

if province is None:
    print("Please enter the full name of a valid Canadian province or territory.")
    sys.exit()

age_input = input("Please enter your age: ").strip()

if not age_input.isdigit():
    print("Please enter a valid number using only digits.")
    sys.exit()

age = int(age_input)
required_age = minimum_age[province]

if age >= required_age:
    print("You have reached the minimum age to apply for a learner's licence.")
else:
    years_to_wait = required_age - age
    print(f"You have to wait {years_to_wait} year(s) to reach the minimum age.")