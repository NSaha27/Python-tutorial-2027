# write a personal information collector program
print("enter the following:")
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
ssn = input("Enter SSN number: ")
dob = input("Enter Date of Birth (DD/MM/YYYY): ")
gender = input("Select gender (M/F/O): ")
address = input("Enter address: ")
phone = input("Enter phone number: ")
email = input("Enter email Id: ")

print()
print("----- Personal Information -----")
print(f"Name: {first_name} {last_name}\nSSN: {ssn}\nDate of Birth: {dob}\nGender: {gender}\nAddress: {address}\nPhone: {phone}\nEmail Id: {email}")
