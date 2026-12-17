password = input("Enter the password:")
if len(password) >8:
    print("Strong")
elif len(password) ==8:
    print("medium")
else:
    print("weak")