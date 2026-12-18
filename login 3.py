# in the place of user you have to write user as you want, in the place of password you have to write password as you want and in the place of mob you have to write mobail no as you want in the code not in input.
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