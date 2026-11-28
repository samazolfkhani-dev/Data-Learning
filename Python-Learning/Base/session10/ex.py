# Ex1 --------------------------------------------------
class BankAccount :
    bank_name = "Aseman"
    def __init__(self , account_number , owner , balance):
        self.__account_number = account_number
        self.__owner = owner
        self.__balance = balance

    def despite(self , amount):
        self.__balance += amount
        return self.__balance
    
    def withdraw(self , amount):
        if amount < self.__balance :
            self.__balance -= amount
            return self.__balance
        else :
            return "Amount is Higher than Balance!"

    def transfer(self , account , amount):
        if amount < self.__balance :
            self.__balance -= amount
            account.__balance += amount
        else :
            return "Amount is Higher than Balance!"

    @property
    def balance(self):
        print(self.__balance)

    @classmethod
    def rename(cls , new):
        cls.bank_name = new


a1 = BankAccount(12 , "sama" , 1000)
a2 = BankAccount(13 , "sima" , 500)
a1.balance
a2.balance
a1.transfer(a2 , 250)
a1.balance
a2.balance
print(a2.withdraw(300))
BankAccount.rename("sama")
print(a1.bank_name)