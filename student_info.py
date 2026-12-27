#student_info.py
first_name = input('Enter your first name:')
surname = input("Enter your surname: ")
print(f"Welcome {first_name} {surname}!")
#3 Display the name in UPPERCASE using .upper() and in Title Case using .title()
print(f"Uppercase first name: {first_name.upper()}")
print(f"Title case Name: {first_name.title()}")
#4 calculate and display age in months (age x 12)
age = int(input("Enter your age: "))
age_in_months = age * 12
print(f"Age in months: {age_in_months} months")
#Round the favourite number to 2 decimal places
fav_number = float(input("Enter your favourite number: "))
rounded_fav_number = round(fav_number, 2)
print(f"Rounded favourite number: {rounded_fav_number}")
# print the data type of each collected value
print("\n--- Data Types ---")
print(f"First name type: {type(first_name)}")
print(f"Surname type: {type(surname)}")
print(f"Age type: {type(age)}")
print(f"Age in months type: {type(age_in_months)}")
print(f"Favourite number type: {type(fav_number)}")
print(f"Rounded favourite number type: {type(rounded_fav_number)}")
