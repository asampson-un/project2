from PyQt6.QtWidgets import *
from gui import *
import re

#do not use a csv for info, instead use a txt in a format like this:
#FirstName: //first ,LastName: \\last ,Password: //pass ,Balance: //bal , SavingBalance: //saveBal
#use re.search to find specific line from FirstName: //first and LastName: //last (look at lab4 for example)

#open button dissapears when account exists and is opened, reappears when user presses exit account
#all account stuff appear when open button dissapears
#re enter pass entry and label appear when account does not exist, open changes to CREATE
#-open hides text changes back to OPEN, re enter hides, account stuff appear


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)