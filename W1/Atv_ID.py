"""Author: Willian Ramos SIlva"""



print("Please enter the following information:")
print()
First = input(f"First name: ")
Last=input(f"Last name: ")
Email_Address=input(f"Email Address: ")
Phone_number=input(f"Phone number: ")
Job_title=input(f"Job title: ")
ID_Number=input(f"ID Number: ")

print("The ID Card is:")
print("-----------------------------------------")
print(f"{Last.upper()}, {First}")
print(f"{Job_title.title()}")
print(f"""ID: {ID_Number}""")
print()
print(f"{Email_Address.lower()}")
print(f"{Phone_number}")
print("-----------------------------------------")