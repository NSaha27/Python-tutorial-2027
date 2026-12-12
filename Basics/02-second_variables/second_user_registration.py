## create a user-registration system
# accept inputs from user save them in different variables and print them in a structured way

'''
# user 1
u1_username = input("Enter username: ")
u1_fullname = input("Enter full name: ")
u1_gender = input("Enter gender (M/F/O): ")
u1_address = input("Enter address: ")
u1_phone = input("Enter phone number: ")
u1_email = input("Enter email address: ")
u1_password = input("Enter password: ")
u1_confirm_password = input("Confirm Password: ")

if u1_password != u1_confirm_password:
  print("*confirm password must be same as password!")
else:
  print(f"\n\nUser 1 details:\nUsername: {u1_username}\nFull name: {u1_fullname}\nGender: {u1_gender}\nAddress: {u1_address}\nPhone: {u1_phone}\nEmail: {u1_email}\nPassword: {u1_password}")
'''

# user 2
u2_username = input("Enter username: ")
u2_fullname = input("Enter full name: ")
u2_gender = input("Select gender (M/F/O): ")
u2_address = input("Enter address: ")
u2_phone = input("Enter phone number: ")
u2_email = input("Enter email address: ")
u2_password = input("Enter password: ")
u2_confirm_password = input("Confirm password: ")

if u2_password != u2_confirm_password:
  print("*password and confirm password must be same!")
else:
  print(f"\n\nUser 2 details:\nUsername: {u2_username}\nFull name: {u2_fullname}\nGender: {u2_gender}\nAddress: {u2_address}\nPhone: {u2_phone}\nEmail: {u2_email}\nPassword: {u2_password}")