"""
A simple desktop password generator application using PyQt6.

This module contains all the logic for the user interface and the core
password generation and clipboard functionality.
"""

import sys
import random
import string
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication


BASE_DIR = Path(__file__).resolve().parent


class UI(QMainWindow):
    """
    The main window for the Password Generator application.

    This class manages the UI, handles button clicks, generates the password
    based on user input, and copies it to the clipboard.
    """
    def __init__(self):
        """
        Initializes the main application window.

        Loads the UI from 'main.ui' and connects the button signals to their
        respective methods.
        """
        super(UI, self).__init__()

        ui_path = BASE_DIR / "main.ui"
        uic.loadUi(ui_path, self)

        self.setWindowTitle("Password Generator")

        self.generate_pushButton.clicked.connect(self.generate)
        self.copy_pushButton.clicked.connect(self.copy)

        self.show()

    def generate(self):
        """
        Generates a random password based on user-specified length.

        The password includes a mix of letters, digits, and punctuation.
        It then displays the generated password in the UI.
        """
        characters = string.ascii_letters + string.digits + string.punctuation
        if self.lineEdit.text() == "":
            self.passwordlabel.setText("Enter your password length!")
            self.lineEdit.setText("")
        else:
            password_length = int(self.lineEdit.text())
            password = "".join(random.sample(characters, k=password_length))
            self.passwordlabel.setText(password)
            self.lineEdit.setText("")

    def copy(self):
        """Copies the currently displayed password to the system clipboard."""
        clipboard = QApplication.clipboard()
        clipboard.setText(self.passwordlabel.text())


app = QApplication(sys.argv)
UIWindow = UI()
app.exec()
