#Login system simulation
#Store the correct password (python123) in a variable.
#Create a Boolean variable logged_in and set it to False.
#Use a while loop to keep asking the user for a password while logged_in is False.
#If the password is correct, change logged_in to True and display "Login successful!".
#If the password is incorrect, display "Incorrect password. Try again." and ask again.
# Important: The user has an unlimited number of attempts. The program should stop asking for a password only after a successful login.


password = "12345"

logged_in = False

attempts = 0

# password2="12345"

# if (password == password2):
#     logged_in = True


# if (logged_in == True):
#     print("Success")
# else:
#     print("Fail")

#loging form with three attempts only

while logged_in == False and attempts < 3: #while not (logged_in == True)
    user_input = input("Enter the password > ")
    attempts = attempts + 1

    if (user_input == password):
        print("Successful login")
        logged_in = True
    else:
        print("Login failed. Try again.")

if logged_in == False:
    print("Too many failed attempts. Access denied.")
