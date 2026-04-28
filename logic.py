from PyQt6.QtWidgets import *
from gui import *
import re
import accounts

#do not use a csv for info, instead use a txt in a format like this:
# (, -> newline)
#FirstName: //first ,LastName: //last ,Password: //pass ,Balance: //bal , SavingBalance: //saveBal
#use re.search to find specific line from FirstName: //first and LastName: //last (look at lab4 for example)

#open button disables when account exists and is opened, reenables when user presses exit account
#all account stuff appear when open button dissapears
#re enter pass entry and label appear when account does not exist, open changes to CREATE
#-open hides text changes back to OPEN, re enter hides, account stuff appear

#when account doesnt exist, set hello label to "this account does not exist" and about label to "please re enter password to create account"
#exit account should update account info with account's vars

#when pass is wrong(name is correct) set hello label to "inccorect password"

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.repass_Entry.setEnabled(0)

        self.repass_Label.setEnabled(0)
        self.amount_Label.setEnabled(0)
        self.amount_Entry.setEnabled(0)
        self.options_Combo.setEnabled(0)
        self.log_Text.setText("")
        self.about_Label.setText("")
        self.hello_Label.setText("")
        self.bal_Label.setText("")