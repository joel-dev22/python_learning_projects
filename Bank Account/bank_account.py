class Account:
    def __init__(self, name, ifsc_code, balance, account_no):
        self.balance = balance
        self.account_no = account_no
        self.name = name
        self.ifsc_code = ifsc_code

    def debit(self, debit_amount):
        if debit_amount > 0:
            if self.balance >= debit_amount:
                self.balance -= debit_amount
                print(f"Rs.{debit_amount} is debited from your Account. Remaining balance is: Rs.{self.balance}")
            else:
                print("Insufficent balance!")
        else:
            print("Please enter a positive value.")

    def credit(self, credit_amount):
        if credit_amount > 0:
            self.balance += credit_amount
            print(f"Rs.{credit_amount} is credited to your Account. Remaining balance is: Rs.{self.balance}")
        else:
            print("Please enter a positive value")

    def show_balance(self):
        print(f"Current account balance is: Rs.{self.balance}")

    def show_details(self):
        print(f"Account holder name: {self.name} \nAccount number: {self.account_no} \nIFSC Code of the branch: {self.ifsc_code} \nAccount balance: Rs.{self.balance}")

A1 = Account("Joel", "FDRL0001911", 40000, 19110100054291)

need_service = True
while need_service:
    
    choice = input("\nWelcome to Federal Bank!. \nChoose your options. \n1. Know your Account details. \n2. Know your balance. \n3. Cash Withdrawal. \n4. Cash deposit.\n5. Exit.\n")

    if choice == "1":
        A1.show_details()

    elif choice == "2":
        A1.show_balance()

    elif choice == "3":
        try:
            amount = int(input("Enter your amount for withdrawal: "))
            A1.debit(amount)
        except ValueError:
            print("Please enter a valid number")

    elif choice == "4":
        try:
            amount = int(input("Enter your amount for deposit: "))
            A1.credit(amount)
        except:
            print("Please enter a valid number")
        
    elif choice == "5":
        need_service = False
        print("Thank you for using the services of Federal Bank!")

    else:
        print("Please select a valid option between 1 to 5.")



        