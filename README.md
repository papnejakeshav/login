# Python Login Authentication System

## 📌 Project Description
This is a simple Python Login Authentication System that checks the user's username, password, and mobile number using nested `if-else` statements.

The program allows login only when all three credentials match the predefined values in the code.

## 💻 Source Code

```python
user = input("Enter your user name :")

if user == "any name":
    pw = input("Enter your password :")
    if pw == "any password":
        mob = input("Enter your mobile number :")
        if mob == "7172737475":
            print("Login success")
        else:
            print("Mobile number is incorrect")
    else:
        print("password is incorrect")
else:
    print("User name is incorrect")
```

## ⚙️ How It Works

1. **Username Verification:** The program asks the user to enter a username and checks it against the username stored in the code.
2. **Password Verification:** If the username is correct, the program asks for a password and verifies it.
3. **Mobile Number Verification:** If the password is correct, the program asks for a mobile number and checks it.
4. **Login Success:** If all three credentials are correct, it displays `Login success`.

## 📋 Output

**When all details are correct:**
```text
Enter your user name :any name
Enter your password :any password
Enter your mobile number :7172737475
Login success
```

**When username is incorrect:**
```text
User name is incorrect
```

**When password is incorrect:**
```text
password is incorrect
```

**When mobile number is incorrect:**
```text
Mobile number is incorrect
```

## 🛠️ Technologies Used
- Python 3
- Nested If-Else Statements
- Input and Output Functions

## 🎯 Concepts Covered
- Variables
- User Input (`input()`)
- Conditional Statements
- Nested If-Else
- String Comparison

## ▶️ How to Run
1. Install Python 3.
2. Copy the source code.
3. Save the file as `login.py`.
4. Open the terminal.
5. Run the command:

```bash
python login.py
```

## 📝 Note
The username, password, and mobile number are predefined directly inside the code. They are not requested as configuration inputs.
