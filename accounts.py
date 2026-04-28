
class Account():
    def __init__(self,password, firstname, lastname, balance =0.00):
        self.__password = password
        self.__firstName = firstname
        self.__lastName = lastname
        self.__balance = balance

        if self.__balance < 0: self.__balance = 0


    def withdraw(self, amount):
        if amount > self.__balance or amount <= 0:
            return 0
        else:
            self.__balance -= amount
            return 1


    def deposit(self, amount):
        if amount <= 0:
            return 0
        else:
            self.__balance += amount

    def getBalance(self):
        return self.__balance

    def getFirstName(self):
        return self.__firstName

    def getLastName(self):
        return self.__lastName

    def getPassword(self):
        return self.__password