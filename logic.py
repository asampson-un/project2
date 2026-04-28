from PyQt6.QtWidgets import *
from accounts import Account
from gui import *
import re

#do not use a csv for info, instead use a txt in a format like this:
# (, -> newline)
#FirstName: //first ,LastName: //last ,Password: //pass ,Balance: //bal
#use re.search to find specific line from FirstName: //first and LastName: //last (look at lab4 for example)

#open button disables when account exists and is opened, reenables when user presses exit account
#all account stuff appear when open button dissapears
#re enter pass entry and label appear when account does not exist, open changes to CREATE
#-open hides text changes back to OPEN, re enter hides, account stuff appear

#when account doesnt exist, set hello label to "this account does not exist" and about label to "please re enter password to create account"
#exit account should update account info with account's vars

#when pass is wrong(name is correct) set hello label to "incorrect password"

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.account = Account()
        self.prevAccount = Account()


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
        _file = open("accounts.txt", "a+")
        _file.close()

        self.open_Button.clicked.connect(self.openAccount)

    def openAccount(self):
        if not self.repass_Entry.isEnabled(): #not current trying to create new account
            self.account.setName(self.first_Entry.text(), self.last_Entry.text())
            self.account.setPassword(self.pass_Entry.text())
            print(self.account)

            index = self.whereAccountIs()
            if not index== -1: #account exists
                #if password given is same as password in file keep going(if not dont + give warning of wrong password)
                #keep going: open all account stuff, allow withdraw and deposit + exit account/confirm
                pass
            else: #account does not exist
                self.repass_Entry.setEnabled(1)
                self.hello_Label.setText("This account does not exist")
                self.about_Label.setText("please re-enter password to create account")
                #set prev account to current account details
        else: #trying to create account
            #check if re-password is same as entered and if the name is the same as before
            pass

    #might not need, instead be coupled in openAccount?
    def createAccount(self):
        pass

    def closeAccount(self):
        index = self.whereAccountIs()
        if not index == -1: #replace balance (index+2) with new value
            prevLines = ""
            #get all lines before rewrite
            with open("accounts.txt", "r") as file: prevLines = file.readlines()
            with open("accounts.txt", "w") as file:
                for (_idx, line) in enumerate(prevLines):
                    if _idx == index+2:
                        file.writelines(f"Balance: {self.account.getBalance()}\n")
                    else:
                        file.writelines(line)
        else: #append to end
            with open("accounts.txt", "a") as file:
                file.writelines(str(self.account))

    def whereAccountIs(self):
        #if account exists give a num for which line in file
        #line under will have password
        #line under that will have balance
        #if not give -1
        with open("accounts.txt", "r") as file:
            for(_idx, line) in enumerate(file):
                if f"FirstName: {self.account.getFirstName()}, LastName: {self.account.getLastName()}" in line:
                    return _idx
        return -1