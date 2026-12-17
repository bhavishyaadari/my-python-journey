balance = 10000
amount_withdraw = int(input("Enter the amount: ")) 
if amount_withdraw <=balance:
    balance-=amount_withdraw
    print("withdraw money")
    print("remaining money=", balance)
    print(" Thank you")
else:
    print("can't withdraw") 
    print("Thank you")