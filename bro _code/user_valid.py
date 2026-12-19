username = input("enter username>")
if len(username) > 12:
    print("your username is too long")
elif not username.find(" ") == -1:
    print("username is contains space")
elif not username.isalpha():
    print("username contains digits and is invalid")
else:
    print("username valid")
