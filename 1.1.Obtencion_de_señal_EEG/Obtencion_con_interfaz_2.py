import sys
import numpy as np
import csv
import time
from pyOpenBCI import OpenBCICyton
import os
import pandas as pd
import serial
from PyQt5.QtSql import *
from PyQt5.QtCore import Qt, QModelIndex
from PyQt5.QtWidgets import QWidget, QApplication, QVBoxLayout, QPushButton, QMessageBox, QHBoxLayout, QLineEdit, QLabel, QGridLayout
from PyQt5.QtWidgets import QWidget, QApplication, QInputDialog, QVBoxLayout, QPushButton, QMessageBox , QComboBox
import subprocess
# Creamos la clase que heredara métodos y componentes de QWidget
i=0
class PYQT_BD(QWidget):
    def __init__(self, parent=None):
        super(PYQT_BD, self).__init__(parent)

        btnInginfo = QPushButton('Ingresar informacion') # Boton para eliminar datos
        btnInginfo.clicked.connect(self.inginfo)

        btnCargar = QPushButton('Capturar señal') # Boton para cargar y mostrar los datos
        btnCargar.clicked.connect(self.cargarDatos) # función al hacer click sobre el boton

        btnMostrar = QPushButton('Mostrar señal') # Boton agregar datos
        btnMostrar.clicked.connect(self.mostrarDatos) # función al hacer click sobre el boton

        btnEliminar = QPushButton('Eliminar') # Boton para eliminar datos
        btnEliminar.clicked.connect(self.eliminarDatos)

        hbx = QHBoxLayout() # Declaramos un QHBoxLayout
        # Agregamos los elementos al layout
        hbx.addWidget(btnInginfo)
        hbx.addWidget(btnCargar)
        hbx.addWidget(btnMostrar)
        hbx.addWidget(btnEliminar)

        vbx = QVBoxLayout()
        vbx.addLayout(hbx)
        vbx.setAlignment(Qt.AlignTop)
        #vbx.addWidget(self.table)

        self.setWindowTitle("Captura de señal") # Titulo de la ventana
        self.resize(400, 200) # Tamaño de la ventana
        self.setLayout(vbx) # Layout de la ventana

    
    def inginfo(self):
            #codigo nuevo
            # Obtener la ubicación del script actual
            current_script = os.path.abspath(__file__)
            script_directory = os.path.dirname(current_script)

            # Construir la ruta al archivo 'datos_info.py' en la misma carpeta
            datos_info_path = os.path.join(script_directory, 'datos_info.py')

            #codigo se mantiene
            subprocess.call(["python", datos_info_path], shell=True)

      # Método para agregar datos a la base de datos
    def cargarDatos(self):
        value, ok = QInputDialog.getText(self, "Captura", "Indique la cantidad de señales que desea capturar:")
        if ok and value != '' : 
            print('num:', value)
            len=int(value)
            date=[]
            matriz=[len,1]
            def print_raw(sample):
                global i
                time.sleep(0.05)
                print(sample.channels_data)
                date.append(sample.channels_data)
                matriz=np.array(date,float)
                if i==len:
                    board.stop_stream()
                    i=0
                    print("\n********************************************************************************")
                    print(matriz)
                    #Cambiar nombre para cuando sea nuevo
                    with open("AndresR_4.csv",'a+',newline="") as f:
                        k= csv.writer(f)
                        #igual cambia nombre
                        with open("AndresR_4.csv",'r',newline="") as f:
                            reader=csv.reader(f)
                            if not [row for row in reader]:
                                k.writerow(["Canal 1", "Canal 2", "Canal 3", "Canal 4", "Canal 5", "Canal 6", "Canal 7", "Canal 8"])
                                k.writerows(matriz)
                            else:
                                k.writerows(matriz)
                            preply = QMessageBox.information(self, "QMessageBox.information()",
                    "Señal capturada")
                i = i + 1

            board = OpenBCICyton(port='COM5', daisy=False)
            board.start_stream(print_raw)
            
        if ok and value == '' :
            preply = QMessageBox.critical(self, "QMessageBox.critical()",
                "No indicó el número")

            # Método para insertar datos en la base de datos
    def mostrarDatos(self, event): 
        file = 'AndresR_4.csv'
        #if(os.path.exists(file) and os.path.isfile(file)):
            #mostrarDataframe.mostrar_tabla()

        if(os.path.exists(file) and os.path.isfile(file)): 
            current_script = os.path.abspath(__file__)
            script_directory = os.path.dirname(current_script)

            # Construir la ruta al archivo 'datos_info.py' en la misma carpeta
            datos_info_path = os.path.join(script_directory, 'mostrarDataframe.py')
            subprocess.call(["Python",datos_info_path], shell=True)
        else: 
            preply = QMessageBox.critical(self, "QMessageBox.critical()",
                "Archivo no encontrado")
            PYQT_BD()

        # Metodo para eliminar datos de la base de datos
    def eliminarDatos(self, event):
        file = "AndresR_4.csv"
        items = ("Ultima señal", "Todo el archivo")
        value, ok = QInputDialog.getItem(self, "getItem()", "¿Qué desea eliminar?", items, 2)
        if ok : print('Eliminar:', value)
        if value == 'Ultima señal':
            if(os.path.exists(file) and os.path.isfile(file)): 
                value2, ok = QInputDialog.getText(self, "getText()", "Indique numero de señales a eliminar:")
                if ok and value2 != '' : print('num:', value2)
                num=int(value2)
                df=pd.read_csv('AndresR_4.csv')
                df=df.iloc[:-num]
                df.to_csv('AndresR_4.csv',index=False)
                preply = QMessageBox.information(self, "QMessageBox.information()",
                "Señal borrada") 
            else: 
                preply = QMessageBox.critical(self, "QMessageBox.critical()",
                "Archivo no encontrado")
                PYQT_BD()
        if value == 'Todo el archivo':
            if(os.path.exists(file) and os.path.isfile(file)): 
                os.remove(file) 
                preply = QMessageBox.information(self, "QMessageBox.information()",
                "Archivo borrado")
            else: 
                preply = QMessageBox.critical(self, "QMessageBox.critical()",
                "Archivo no encontrado")
                PYQT_BD()

if __name__ == '__main__':
    app = QApplication(sys.argv) # Creamos una instancia de "QApplication"
    ejm = PYQT_BD() # Instancia de nuestra clase "PYQT_DB"
    #ejm.init('personas', 'QSQLITE') 
    ejm.show() # Ejecutamos la ventana
    sys.exit(app.exec_()) # Cerramos el proceso