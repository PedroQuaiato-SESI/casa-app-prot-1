from PySide6 import QtCore, QtWidgets, QtGui
from pyfirmata import Arduino, util

class ModulesMobile:
    def __init__(self):
        
        self.app = QtWidgets
        self.layout = self.app.QVBoxLayout(self)

    def button(self, text: str, callback):
        try:

            button = self.app.QPushButton(text)
            return button.clicked.connect(callback)

        except Exception as erro:
            print("Erro ao configurar corretamente o botão: ", erro)

    def layout_configuration(self, element):
        try:

            # adicionar elementos no ambiente
            return self.layout.addLayout(element)

        except Exception as erro:
            print("Erro ao configurar o layout basico: ", erro)
    
    

        