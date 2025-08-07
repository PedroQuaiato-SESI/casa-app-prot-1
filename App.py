from PySide6 import QtCore, QtWidgets, QtGui
from pyfirmata import Arduino, util

class App:
    def __init__(self):
        try:

            pass

        except Exception as erro:
            print("Erro ao iniciar o aplicativo: ", erro)