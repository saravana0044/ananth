

account_number = 90001234
account_holder ="ananth"
balance = 10000

while True:
    print("\n -------- ATM MENU --------")
    print("1.check balance")
    print("2.deposit money")
    print("3.with draw")
    print("4.account details")
    print("5.exit")

    a=input("enter your choice:")

    if a=="1":
        print("current balance :",  balance)
    elif a=="2":
        a=int(input("Enter amount to deposit: "))

        if a>0:
            balance=balance+a
            print("Updated Balance: ",balance)
        else:
            print("Please enter a valid amount")
    elif a=="3":
       a=int(input("Enter amount to withdraw: "))

       if a<=0:
            print("Please enter a valid amount.")
       elif a>balance:
            print("Insufficient Balance")
       else:
            balance=balance-a
            print("Remaining Balance: ", balance)
    elif a=="4":
        print("\n -------Account Details------")
        print("Account number :",account_number)
        print("Account holder :",account_holder)
        print("Current balance :",balance)
    elif a=="5":
        print("Thanking for your visit")
        break
        
