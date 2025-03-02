import sys
import numpy as np
import csv
import time
from pyOpenBCI import OpenBCICyton
import os
import pandas as pd
from PyQt5.QtSql import *
from PyQt5.QtCore import Qt, QModelIndex
from PyQt5.QtWidgets import QWidget, QApplication, QVBoxLayout, QPushButton, QMessageBox, QHBoxLayout, QLineEdit, QLabel, QGridLayout
from PyQt5.QtWidgets import QWidget, QApplication, QInputDialog, QVBoxLayout, QPushButton, QMessageBox , QComboBox
import subprocess

# Creamos la clase que heredara métodos y componentes de QWidget
i=0
class INFO(QWidget):
    def __init__(self, parent=None):
        super(INFO, self).__init__(parent)

         

        self.lblName = QLabel("Nombre:") # Campo de texto para ingresar nombre
        self.txtName = QLineEdit()
        self.txtName.setPlaceholderText("Nombre de la persona")

        self.lblID = QLabel("Paciente N°:") 
        self.txtID = QLineEdit()
        self.txtID.setPlaceholderText("Numero de paciente")

        self.lblDiscap = QLabel("¿Discapacidad?:")
        self.txtDiscap = QComboBox()
        self.txtDiscap.addItems(["Si","No"])
        

        grid = QGridLayout() # Declaramo sun gridlayout en donde ingresaremos todos los widget
        grid.addWidget(self.lblName, 1, 0)
        grid.addWidget(self.txtName, 1, 1)
        grid.addWidget(self.lblID, 2, 0)
        grid.addWidget(self.txtID, 2, 1)
        grid.addWidget(self.lblDiscap, 3, 0)
        grid.addWidget(self.txtDiscap, 3, 1)

        btnMostrar2 = QPushButton('Mostrar datos') # Boton agregar datos
        btnMostrar2.clicked.connect(self.cargarDatos2)

        hbx = QHBoxLayout()
        hbx.addWidget(btnMostrar2)

        vbx = QVBoxLayout()
        vbx.addLayout(grid)
        vbx.addLayout(hbx)
        vbx.setAlignment(Qt.AlignTop)
        #vbx.addWidget(self.table)

        self.setWindowTitle("Base de datos") # Titulo de la ventana
        self.resize(400, 200) # Tamaño de la ventana
        self.setLayout(vbx) # Layout de la ventana

    def cargarDatos2(self,event):
        
        paciente =self.txtID.text()
        nombre = self.txtName.text()
        Discap = self.txtDiscap.currentText()
    
        with open('informacion.csv', 'a+', newline='') as csvfile:
            spamwriter = csv.writer(csvfile, delimiter=' ',
                                quotechar='|', quoting=csv.QUOTE_MINIMAL)
            with open("informacion.csv",'r',newline="") as csvfile:
                reader=csv.reader(csvfile)
                if not [row for row in reader]:
                    spamwriter.writerow(["Nombre"+','+"N paciente"+','+"Discapacidad"])
                    spamwriter.writerow([nombre+','+paciente+','+Discap])
                else:
                    spamwriter.writerow([nombre+','+paciente+','+Discap])
            '''
            with open("informacion.csv",'r',newline="") as f:
                reader=csv.reader(f)
                if not [row for row in reader]:
                    k.writerow(["Nombre", "N paciente", "Discapacidad"])
                    k.writerows(nombre)
                else:
                    k.writerows(nombre)
                    '''

        file = 'informacion.csv'
        if(os.path.exists(file) and os.path.isfile(file)):
            current_script = os.path.abspath(__file__)
            script_directory = os.path.dirname(current_script)

            # Construir la ruta al archivo 'datos_info.py' en la misma carpeta
            datos_info_path = os.path.join(script_directory, 'mostrarinfo.py')
            subprocess.call(["Python",datos_info_path], shell=True)

        else: 
            preply = QMessageBox.critical(self, "QMessageBox.critical()",
                "Archivo no encontrado")
            INFO()
            
    
if __name__ == '__main__':
    app = QApplication(sys.argv) # Creamos una instancia de "QApplication"
    ejm2 = INFO() # Instancia de nuestra clase "PYQT_DB"
    #ejm.init('personas', 'QSQLITE') 
    ejm2.show() # Ejecutamos la ventana
    sys.exit(app.exec_()) 