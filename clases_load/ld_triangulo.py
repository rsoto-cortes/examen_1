from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases import triangulo
from clases.triangulo import Triangulo

class dialogoTriangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/triangulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_area)

    def calcular_area(self):
        triangulo = Triangulo()
        triangulo.base = float(self.ent_b.text())
        triangulo.altura = float(self.ent_a.text())
        area = triangulo.area()
        self.lbl_resultado.setText(f"Su Resultado es: {area}")