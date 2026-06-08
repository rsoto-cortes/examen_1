from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.rectangulo import Rectangulo

class dialogoRectangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/rectangulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_area)

    def calcular_area(self):
        rectangulo = Rectangulo()
        rectangulo.base = float(self.ent_b.text())
        rectangulo.altura = float(self.ent_a.text())
        area = rectangulo.area()
        self.lbl_resultado.setText(f"Su Resultado es: {area}")