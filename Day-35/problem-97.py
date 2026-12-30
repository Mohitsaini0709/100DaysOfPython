# 1. Constructor (__init__) mein private variable __balance = 1000 rakho.
# 2. deposit(amount) method banao.
# 3. Agar amount positive hai toh balance update karo.
# 4. Agar amount negative ya zero hai toh "Invalid Amount" print karo.
# 5. show_balance() method se balance print karo.
class bank:
    def __init__(self):
        self.__balance = 1000

    def deposit(self , amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit Succesfully")
        else:
            print("Deposit Decline")

    def showBalance(self): 
        print(self.__balance)                  

account = bank()        
account.deposit(3000)
account.showBalance()