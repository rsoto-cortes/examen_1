from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic
from clases_load.ld_circulo import dialogoCirculo
from clases_load.ld_rectangulo import dialogoRectangulo
from clases_load.ld_triangulo import dialogoTriangulo

class menuPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/menu_principal.ui", self)
        
        self.actionCirculo.triggered.connect(self.abrir_circulo)
        self.actionRectangulo.triggered.connect(self.abrir_rectangulo)
        self.actionTriangulo.triggered.connect(self.abrir_triangulo)
        self.actionSalir.triggered.connect(self.close)

    def abrir_circulo(self):
        dialogo = dialogoCirculo()
        dialogo.exec_()

    def abrir_rectangulo(self):
        dialogo = dialogoRectangulo()
        dialogo.exec_()

    def abrir_triangulo(self):
        dialogo = dialogoTriangulo()
        dialogo.exec_()