
class Account():
    def __init__(self,password :str ="" , firstname :str ="" , lastname :str ="", balance :float =0.00) ->None:
        """
        Initialize account with given parameters
        :param password: Account password
        :param firstname: Account first name
        :param lastname: Account last name
        :param balance: Account balance
        """
        self.__password :str = password
        self.__firstName :str = firstname
        self.__lastName :str = lastname
        self.__balance :float = balance

        if self.__balance < 0: self.__balance = 0


    def withdraw(self, amount :float) -> bool:
        """
        Withdraw from balance if large enough balance and amount larger than 0.01
        :param amount: Amount to withdraw from account
        :return: If successfully withdraw amount from balance
        """
        if amount > self.__balance or amount < 0.01:
            return False
        else:
            self.__balance -= amount
            return True


    def deposit(self, amount :float) -> bool:
        """
        Deposit to balance if amount is larger than 0.01
        :param amount: Amount to deposit into account
        :return: If successfully deposit amount into balance
        """
        if amount < 0.01:
            return False
        else:
            self.__balance += amount
            return True

    def getBalance(self) -> float:
        """
        Get balance value of account
        :return: Balance value
        """
        return self.__balance

    def getFirstName(self) -> str:
        """
        Get first name of account
        :return: First name
        """
        return self.__firstName

    def getLastName(self) -> str:
        """
        Get last name of account
        :return: Last name
        """
        return self.__lastName

    def getPassword(self) -> str:
        """
        Get password of account
        :return: password
        """
        return self.__password

    def setName(self, first :str, last :str) -> None:
        """
        Change first name and last name
        :param first: New first name
        :param last: New last name
        """
        self.__firstName = first
        self.__lastName = last

    def setPassword(self, password :str) -> None:
        """
        Change password
        :param password: New password
        """
        self.__password = password

    def setBalance(self, amount :float) -> None:
        """
        Set balance to new value
        :param amount: New balance
        """
        self.__balance = amount
        if self.__balance <0: self.__balance =0

    def __str__(self) -> str:
        """
        Give account details in nice string format
        :return: Account details
        """
        return f"FirstName: {self.__firstName}, LastName: {self.__lastName}\nPassword: {self.__password}\nBalance: {self.__balance:.2f}\n"