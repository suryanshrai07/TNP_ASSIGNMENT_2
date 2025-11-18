# NAME – SURYANSH RAI
# ENROLLMENT – 0103CS231425 
# BATCH – 6 
# BATCH TIME – 12:10 TO 01:50 


logged_user = ''
logged = False
users = {}

def register():
    global users
    name = input("Enter username: ")
    if name in users:
        print("User already exists")
    else:
        pwd = input("Enter password: ")
        email = input("Enter email: ")
        age = input("Enter age: ")
        phone = input("Enter phone number: ")
        address = input("Enter address: ")
        city = input("Enter city: ")
        state = input("Enter state: ")
        country = input("Enter country: ")
        pincode = input("Enter pincode: ")
        gender = input("Enter gender: ")
        users[name] = {
            "password": pwd,
            "profile": {
                "name": name,
                "email": email,
                "age": age,
                "phone": phone,
                "address": address,
                "city": city,
                "state": state,
                "country": country,
                "pincode": pincode,
                "gender": gender
            }
        }
        print("Registration successful")

def login():
    global logged, logged_user
    if logged:
        print("Already logged in as", logged_user)
        return
    name = input("Enter username: ")
    pwd = input("Enter password: ")
    if name in users and users[name]["password"] == pwd:
        logged = True
        logged_user = name
        print("Welcome,", name)
    else:
        print("Invalid username or password")

def show_profile():
    global logged, logged_user
    if not logged:
        print("Please login first")
        return
    print("Profile details:")
    for k, v in users[logged_user]["profile"].items():
        print(k, ":", v)

def update_profile():
    global logged, logged_user
    if not logged:
        print("Please login first")
        return
    print("Available fields to update:")
    for field in users[logged_user]["profile"]:
        print("-", field)
    print("- password")
    choice = input("Enter field name to update: ")
    if choice == "password":
        old_pwd = input("Enter old password: ")
        if old_pwd == users[logged_user]["password"]:
            new_pwd = input("Enter new password: ")
            users[logged_user]["password"] = new_pwd
            print("Password updated successfully")
        else:
            print("Incorrect old password")
    elif choice in users[logged_user]["profile"]:
        new_value = input(f"Enter new value for {choice}: ")
        users[logged_user]["profile"][choice] = new_value
        print(choice, "updated successfully")
    else:
        print("Invalid field")

def logout():
    global logged, logged_user
    if logged:
        print("User", logged_user, "logged out")
        logged = False
        logged_user = ''
    else:
        print("No user is logged in")

def terminate():
    print("Thank you for using LNCT system")
    exit()

def main():
    while True:
        print("\nWelcome in LNCT")
        response = input("""Choose option:
1. Registration
2. Login
3. Profile
4. Update profile
5. Logout
6. Main Menu (show this menu)
7. Exit
Select option 1/2/3/4/5/6/7: """)
        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            # simply loops back and re-displays menu
            continue
        elif response == '7':
            terminate()
        else:
            print("Invalid Choice, Please select correct option")

if __name__ == "__main__":
    main()
