import sys
from PyQt5.QtWidgets import QApplication
from clases_load.ld_menu_principal import menuPrincipal

def main():
    app = QApplication(sys.argv)
    ventana = menuPrincipal()
    ventana.show()
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    main()