from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases import circulo
from clases.circulo import Circulo

class dialogoCirculo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/circulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_area)

    def calcular_area(self):
        circulo = Circulo()
        circulo.radio = float(self.ent_r.text())
        area = circulo.area()
        self.lbl_resultado.setText(f"Su Resultado es: {area:.2f}")