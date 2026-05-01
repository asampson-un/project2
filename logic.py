from PyQt6.QtWidgets import *
from accounts import Account
from gui import *

#do not use a csv for info, instead use a txt in a format like this:
# (, -> newline)
#FirstName: //first ,LastName: //last ,Password: //pass ,Balance: //bal
#re search not needed when splitting each user into many lines

#open button disables when account exists and is opened, reenables when user presses exit account
#all account stuff appear when open button dissapears
#re enter pass entry and label appear when account does not exist, open changes to CREATE
#-open hides text changes back to OPEN, re enter hides, account stuff appear

#when account doesnt exist, set hello label to "this account does not exist" and about label to "please re enter password to create account"
#exit account should update account info with account's vars

#when pass is wrong(name is correct) set hello label to "incorrect password"

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """
        Initialize window and make buttons usable
        """
        super().__init__()
        self.setupUi(self)
        self.account :Account = Account()
        self.prevAccount :Account = Account()


        self.repass_Entry.setEnabled(0)
        self.repass_Label.setEnabled(0)

        self.amount_Label.setEnabled(0)
        self.amount_Entry.setEnabled(0)
        self.options_Combo.setEnabled(0)
        self.exit_Button.setEnabled(0)
        self.confirm_Button.setEnabled(0)
        self.log_Text.setText("")
        self.about_Label.setText("")
        self.hello_Label.setText("")
        self.bal_Label.setText("")

        #create file if it does not exist
        _file :object = open("accounts.txt", "a+")
        _file.close()

        self.open_Button.clicked.connect(self.openAccount)
        self.exit_Button.clicked.connect(self.closeAccount)
        self.confirm_Button.clicked.connect(self.confirmActivity)

    def openAccount(self) -> None:
        """
        OPen account details if account exists, if not attempt to create new account
        """
        self.account.setName(self.first_Entry.text(), self.last_Entry.text())
        self.account.setPassword(self.pass_Entry.text())
        self.account.setBalance(0.0)

        if not self.repass_Entry.isEnabled(): #not currently trying to create new account
            index :int = self.whereAccountIs()
            if not index== -1: #account exists
                #if password given is same as password in file(index+1) keep going(if not dont + give warning of wrong password)
                #keep going: open all account stuff, allow withdraw and deposit + exit account/confirm
                actualPass :str = ""
                with open("accounts.txt", "r") as file:
                    for (_idx, line) in enumerate(file):
                        if _idx == index+1:
                            _pass :str = line.rstrip()
                            actualPass =  _pass.replace("Password: ", "")

                if actualPass == self.account.getPassword():
                    self.keepGoing()
                else: #password not same as in file
                    self.hello_Label.setText("Incorrect Password")

            elif not self.account.getFirstName() == "" and not self.account.getLastName() == "" and not self.account.getPassword() == "" : #account does not exist
                self.repass_Entry.setEnabled(1)
                self.repass_Label.setEnabled(1)
                self.hello_Label.setText("This account does not exist")
                self.about_Label.setText("Please re-enter password to create account")
                #set prev account to current account details
                self.prevAccount.setName(self.account.getFirstName(),self.account.getLastName())
                self.prevAccount.setPassword(self.account.getPassword())
            else: #not enough info
                self.hello_Label.setText("Please fill out all required fields")

        else: #trying to create account
            #check if re-password is same as entered and if the account info is the same as before
            #if so keep going
            if self.account.getFirstName() == self.prevAccount.getFirstName() and self.account.getLastName() == self.prevAccount.getLastName() and self.account.getPassword() == self.prevAccount.getPassword(): #same account details as before
                if self.pass_Entry.text() == self.repass_Entry.text(): #correct repass
                    self.keepGoing()
                else: #does not match
                    self.about_Label.setText("Please re-enter the same password to create an account")

            else: #different account details (may no longer be creating account)
                self.about_Label.setText("")
                self.repass_Entry.setText("")
                self.repass_Label.setEnabled(0)
                self.repass_Entry.setEnabled(0)
                self.openAccount()

    def closeAccount(self) -> None:
        """
        Update account information in file and disable activity widgets and enable account opening widgets
        """
        index :int = self.whereAccountIs()
        if not index == -1: #replace balance (index+2) with new value
            prevLines :str = ""
            #get all lines before rewrite
            with open("accounts.txt", "r") as file: prevLines = file.readlines()
            with open("accounts.txt", "w") as file:
                for (_idx, line) in enumerate(prevLines):
                    if _idx == index+2:
                        file.writelines(f"Balance: {self.account.getBalance():.2f}\n")
                    else:
                        file.writelines(line)
        else: #append to end
            with open("accounts.txt", "a") as file:
                file.writelines(str(self.account))

        # enable opening account things
        self.first_Entry.setEnabled(1)
        self.first_Label.setEnabled(1)
        self.last_Entry.setEnabled(1)
        self.last_Label.setEnabled(1)
        self.pass_Entry.setEnabled(1)
        self.pass_Label.setEnabled(1)
        self.open_Button.setEnabled(1)

        #disable activity stuff
        self.amount_Label.setEnabled(0)
        self.amount_Entry.setEnabled(0)
        self.options_Combo.setEnabled(0)
        self.exit_Button.setEnabled(0)
        self.confirm_Button.setEnabled(0)
        self.log_Text.setText("")
        self.about_Label.setText("")
        self.hello_Label.setText("")
        self.bal_Label.setText("")


    def whereAccountIs(self) -> int:
        """
        Find where account info is in the accounts file give -1 if not found
        :return: index of account info
        """
        #if account exists give a num for which line in file
        #line under will have password
        #line under that will have balance
        #if not give -1
        with open("accounts.txt", "r") as file:
            for(_idx, line) in enumerate(file):
                if f"FirstName: {self.account.getFirstName()}, LastName: {self.account.getLastName()}" in line:
                    return _idx
        return -1

    def keepGoing(self) -> None:
        """
        enable all activity widgets with account information and disable all account opening widgets
        """
        # get balance from account file
        index :int = self.whereAccountIs()
        if not index == -1:
            with open("accounts.txt", "r") as file:
                for (_idx, line) in enumerate(file):
                    if _idx == index + 2:
                        _bal :str = line.rstrip()
                        self.account.setBalance(float(_bal.replace("Balance: ", "")))

        #open all account activities and allow for main processes
        self.hello_Label.setText(f"Hello, {self.account.getFirstName()} {self.account.getLastName()}")
        self.about_Label.setText("What would you like to do today?")
        self.bal_Label.setText(f"${self.account.getBalance():.2f}")

        #disable opening account things
        self.first_Entry.setEnabled(0)
        self.first_Label.setEnabled(0)
        self.last_Entry.setEnabled(0)
        self.last_Label.setEnabled(0)
        self.pass_Entry.setEnabled(0)
        self.pass_Label.setEnabled(0)
        self.repass_Entry.setEnabled(0)
        self.repass_Label.setEnabled(0)

        self.pass_Entry.setText("")
        self.first_Entry.setText("")
        self.last_Entry.setText("")
        self.repass_Entry.setText("")

        self.open_Button.setEnabled(0)

        #enable activity stuff
        self.amount_Label.setEnabled(1)
        self.amount_Entry.setEnabled(1)
        self.options_Combo.setEnabled(1)
        self.exit_Button.setEnabled(1)
        self.confirm_Button.setEnabled(1)
        self.log_Text.setText("")

    def confirmActivity(self) ->None:
        """
        Withdraw/Deposit from account if amount is greater than 0.0
        """
        _prev :float = self.account.getBalance()
        if self.options_Combo.currentText() == "Withdraw": #withdraw
            _enoughBal :bool = True
            try:
                if float(self.amount_Entry.text()) <= 0.0: raise ValueError
                _enoughBal = self.account.withdraw(float(self.amount_Entry.text()))
            except:
                self.about_Label.setText("Please enter a number greater than 0")
            else:
                if _enoughBal:
                    self.about_Label.setText("What would you like to do today?")
                    self.bal_Label.setText(f"${self.account.getBalance():.2f}")
                    self.addToLog(_prev)
                else:
                    self.about_Label.setText("Too Low Amount or Balance")

        elif self.options_Combo.currentText() == "Deposit": #deposit
            _notTooLow :bool = True
            try:
                _notTooLow = self.account.deposit(float(self.amount_Entry.text()))
            except:
                self.about_Label.setText("Please enter a number")
            else:
                if _notTooLow:
                    self.about_Label.setText("What would you like to do today?")
                    self.bal_Label.setText(f"${self.account.getBalance():.2f}")
                    self.addToLog(_prev)
                else: #tried to deposit 0 or less
                    self.about_Label.setText("Please enter a number greater than 0")
        self.amount_Entry.setText("")

    def addToLog(self, prev :float) ->None:
        """
        Update log_Text according to just completed activity
        :param prev: Previous balance amount
        """
        _text = self.log_Text.toPlainText()
        self.log_Text.setText(f"{self.options_Combo.currentText()}: ${float(self.amount_Entry.text()):.2f} |{prev:.2f} -> {self.account.getBalance():.2f}|\n" +_text)


