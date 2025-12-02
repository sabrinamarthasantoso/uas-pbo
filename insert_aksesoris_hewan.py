from dashboard.dashboard_supervisor import Ui_MainWindow as UiDashboard
from models.aksesoris_hewan import AksesorisHewan
from PyQt5.QtWidgets import QMessageBox
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
        def setupUi(self, MainWindow):
                MainWindow.setObjectName("MainWindow")
                MainWindow.resize(800, 600)
                self.centralwidget = QtWidgets.QWidget(MainWindow)
                self.centralwidget.setObjectName("centralwidget")
                self.pushButton = QtWidgets.QPushButton(self.centralwidget)
                self.pushButton.setGeometry(QtCore.QRect(150, 460, 191, 51))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.pushButton.setFont(font)
                self.pushButton.setStyleSheet("QPushButton {\n"
        "    background-color: #444444;\n"
        "    color: white;\n"
        "    border-radius: 8px;\n"
        "    padding: 6px 12px;\n"
        "}\n"
        "\n"
        "QPushButton:hover {\n"
        "    background-color: #333333;\n"
        "}\n"
        "\n"
        "QPushButton:pressed {\n"
        "    background-color: #222222;\n"
        "}")
                self.pushButton.setObjectName("pushButton")
                self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_2.setGeometry(QtCore.QRect(300, 140, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit_2.setFont(font)
                self.lineEdit_2.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit_2.setObjectName("lineEdit_2")
                self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_4.setGeometry(QtCore.QRect(300, 240, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit_4.setFont(font)
                self.lineEdit_4.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit_4.setObjectName("lineEdit_4")
                self.label_3 = QtWidgets.QLabel(self.centralwidget)
                self.label_3.setGeometry(QtCore.QRect(190, 150, 55, 16))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_3.setFont(font)
                self.label_3.setObjectName("label_3")
                self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
                self.pushButton_2.setGeometry(QtCore.QRect(400, 460, 191, 51))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.pushButton_2.setFont(font)
                self.pushButton_2.setStyleSheet("QPushButton {\n"
        "    background-color: #444444;\n"
        "    color: white;\n"
        "    border-radius: 8px;\n"
        "    padding: 6px 12px;\n"
        "}\n"
        "\n"
        "QPushButton:hover {\n"
        "    background-color: #333333;\n"
        "}\n"
        "\n"
        "QPushButton:pressed {\n"
        "    background-color: #222222;\n"
        "}")
                self.pushButton_2.setObjectName("pushButton_2")
                self.lineEdit_5 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_5.setGeometry(QtCore.QRect(300, 290, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit_5.setFont(font)
                self.lineEdit_5.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit_5.setObjectName("lineEdit_5")
                self.lineEdit_7 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_7.setGeometry(QtCore.QRect(300, 390, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit_7.setFont(font)
                self.lineEdit_7.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit_7.setObjectName("lineEdit_7")
                self.label_4 = QtWidgets.QLabel(self.centralwidget)
                self.label_4.setGeometry(QtCore.QRect(200, 200, 55, 16))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_4.setFont(font)
                self.label_4.setObjectName("label_4")
                self.label_6 = QtWidgets.QLabel(self.centralwidget)
                self.label_6.setGeometry(QtCore.QRect(140, 290, 101, 41))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_6.setFont(font)
                self.label_6.setObjectName("label_6")
                self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit.setGeometry(QtCore.QRect(300, 90, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit.setFont(font)
                self.lineEdit.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit.setObjectName("lineEdit")
                self.label = QtWidgets.QLabel(self.centralwidget)
                self.label.setGeometry(QtCore.QRect(220, 10, 471, 51))
                font = QtGui.QFont()
                font.setPointSize(18)
                font.setBold(True)
                font.setWeight(75)
                self.label.setFont(font)
                self.label.setObjectName("label")
                self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_3.setGeometry(QtCore.QRect(300, 190, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit_3.setFont(font)
                self.lineEdit_3.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit_3.setObjectName("lineEdit_3")
                self.label_7 = QtWidgets.QLabel(self.centralwidget)
                self.label_7.setGeometry(QtCore.QRect(180, 340, 101, 41))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_7.setFont(font)
                self.label_7.setObjectName("label_7")
                self.label_8 = QtWidgets.QLabel(self.centralwidget)
                self.label_8.setGeometry(QtCore.QRect(170, 390, 121, 41))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_8.setFont(font)
                self.label_8.setObjectName("label_8")
                self.label_2 = QtWidgets.QLabel(self.centralwidget)
                self.label_2.setGeometry(QtCore.QRect(210, 100, 55, 16))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_2.setFont(font)
                self.label_2.setObjectName("label_2")
                self.lineEdit_6 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_6.setGeometry(QtCore.QRect(300, 340, 291, 41))
                font = QtGui.QFont()
                font.setPointSize(12)
                self.lineEdit_6.setFont(font)
                self.lineEdit_6.setStyleSheet("QLineEdit {\n"
        "    background-color: #FFFFFF;\n"
        "    color: #333333;\n"
        "    border: 2px solid #555555;\n"
        "    border-radius: 6px;\n"
        "    padding: 4px;\n"
        "}\n"
        "\n"
        "QLineEdit:focus {\n"
        "    border: 2px solid #333333;\n"
        "}")
                self.lineEdit_6.setObjectName("lineEdit_6")
                self.label_5 = QtWidgets.QLabel(self.centralwidget)
                self.label_5.setGeometry(QtCore.QRect(190, 240, 51, 31))
                font = QtGui.QFont()
                font.setPointSize(11)
                self.label_5.setFont(font)
                self.label_5.setObjectName("label_5")
                MainWindow.setCentralWidget(self.centralwidget)
                self.menubar = QtWidgets.QMenuBar(MainWindow)
                self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
                self.menubar.setObjectName("menubar")
                MainWindow.setMenuBar(self.menubar)
                self.statusbar = QtWidgets.QStatusBar(MainWindow)
                self.statusbar.setObjectName("statusbar")
                MainWindow.setStatusBar(self.statusbar)

                self.retranslateUi(MainWindow)
                QtCore.QMetaObject.connectSlotsByName(MainWindow)

                self.pushButton.clicked.connect(self.insertData)
                self.pushButton_2.clicked.connect(self.backToDashboard)

        def retranslateUi(self, MainWindow):
                _translate = QtCore.QCoreApplication.translate
                MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
                self.pushButton.setText(_translate("MainWindow", "Insert"))
                self.label_3.setText(_translate("MainWindow", "Nama"))
                self.pushButton_2.setText(_translate("MainWindow", "Back"))
                self.label_4.setText(_translate("MainWindow", "Stok"))
                self.label_6.setText(_translate("MainWindow", "Jenis Hewan"))
                self.label.setText(_translate("MainWindow", "INSERT AKSESORIS HEWAN"))
                self.label_7.setText(_translate("MainWindow", "Warna"))
                self.label_8.setText(_translate("MainWindow", "Ukuran"))
                self.label_2.setText(_translate("MainWindow", "ID"))
                self.label_5.setText(_translate("MainWindow", "Harga"))

        def insertData(self):
                try:
                        id_produk = self.lineEdit.text()
                        nama = self.lineEdit_2.text()
                        stok = int(self.lineEdit_3.text())
                        harga = float(self.lineEdit_4.text())
                        jenis_hewan = self.lineEdit_5.text()
                        warna = self.lineEdit_6.text()
                        ukuran = self.lineEdit_7.text()

                        aksesoris = AksesorisHewan(id_produk, nama, harga, stok, jenis_hewan, warna, ukuran)
                        aksesoris.insert()

                        QtWidgets.QMessageBox.information(None, "Success", "Data berhasil ditambahkan!")

                        # Clear input
                        self.lineEdit.clear()
                        self.lineEdit_2.clear()
                        self.lineEdit_3.clear()
                        self.lineEdit_4.clear()
                        self.lineEdit_5.clear()
                        self.lineEdit_6.clear()
                        self.lineEdit_7.clear()

                except Exception as e:
                        QtWidgets.QMessageBox.warning(None, "ERROR", str(e))

        def backToDashboard(self):
                from dashboard.dashboard_supervisor import Ui_MainWindow as UiDashboard
                self.dashboard_window = QtWidgets.QMainWindow()
                self.ui_dashboard = UiDashboard()
                self.ui_dashboard.setupUi(self.dashboard_window)
                self.dashboard_window.show()

                # Tutup window saat ini
                self.centralwidget.window().close()



if __name__ == "__main__":
        import sys
        app = QtWidgets.QApplication(sys.argv)
        MainWindow = QtWidgets.QMainWindow()
        ui = Ui_MainWindow()
        ui.setupUi(MainWindow)
        MainWindow.show()
        sys.exit(app.exec_())
