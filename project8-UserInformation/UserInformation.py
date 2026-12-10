#UserInformation.py
"""
This program will create a custom class called UserIformation to store
and display information gathered from the user.
"""

class UserInformation:
    """This class stores information collected 
    from the user and can display it."""
    def __init__(self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        self.UserFirstName = UserFirstName
        self.UserLastName = UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
        
    def DisplayName(self):
        print(f"{self.UserLastName.upper()}, {self.UserFirstName.upper()}")
    
    def DisplayAddress(self):
        print(f"{self.UserStreetAddress.upper()}")
        print(f"{self.UserTown.upper()}, {self.UserState.upper()}")



user_number = 0

stop_loop = input("\nEnter STOP to end. Press any key + ENTER to continue. ")

while stop_loop.upper() != "STOP":
    user_number += 1
    
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    street_address = input("Enter your street address: ")
    town = input("Enter your town: ")
    state = input("Enter your state: ")
    email = input("Enter your email address: ")
    
    user = UserInformation(first_name, last_name, street_address, town, state, email)
    
    print(f"\nUser {user_number}:")
    user.DisplayName()
    user.DisplayAddress()
    print(email, end = "\n\n")
    
    stop_loop = input("\nEnter STOP to end. Press any key + ENTER to continue. ")