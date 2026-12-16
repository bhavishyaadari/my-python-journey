maths = int(input("Enter Maths marks: "))
physics = int(input("Enter Physics marks: "))
chemistry = int(input("Enter Chemistry marks: "))
english = int(input("Enter English marks: "))
sanskrit = int(input("Enter Sanskrit marks: "))

total = maths + physics + chemistry + english + sanskrit

percentage = (total / 500) * 100

print("Total marks =", total)
print("Percentage =", percentage, "%")