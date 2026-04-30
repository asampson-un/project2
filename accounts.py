
class Account():
    def __init__(self,password ="", firstname ="", lastname ="", balance =0.00):
        self.__password = password
        self.__firstName = firstname
        self.__lastName = lastname
        self.__balance = balance

        if self.__balance < 0: self.__balance = 0


    def withdraw(self, amount):
        if amount > self.__balance or amount < 0.01:
            return False
        else:
            self.__balance -= amount
            return True


    def deposit(self, amount):
        if amount < 0.01:
            return False
        else:
            self.__balance += amount
            return True

    def getBalance(self):
        return self.__balance

    def getFirstName(self):
        return self.__firstName

    def getLastName(self):
        return self.__lastName

    def getPassword(self):
        return self.__password

    def setName(self, first, last):
        self.__firstName = first
        self.__lastName = last

    def setPassword(self, password):
        self.__password = password

    def setBalance(self, amount):
        self.__balance = amount
        if self.__balance <0: self.__balance =0

    def __str__(self):
        return f"FirstName: {self.__firstName}, LastName: {self.__lastName}\nPassword: {self.__password}\nBalance: {self.__balance:.2f}\n"