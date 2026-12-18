balance = 10000
while True:
    print("_____ATM memu______") 
    print("select the option below")
    print("1.balance")
    print("2.deposit")
    print("3.withdraw")
    print("4.exit")
    choice= int(input("choose an option:")) 
    if int(choice) ==1:
       print("your current balance =",balance)
       print("Thank you for visiting the ATM")
    elif int(choice) ==2:
         deposit =int(input("the amount to deposit:"))
         balance += deposit
         print("your new balance:",balance)
         print("Thank you for visiting the ATM")
    elif int(choice) ==3:
         withdraw =int(input("the amount to withdraw:"))
         if withdraw <=balance:
            balance -= withdraw
            print("your new balance:",balance)
         else:
              print("Soory you can't withdraw their is no enough balance in your account") 
    else:
         print("Thank you for visiting the ATM")   
         break