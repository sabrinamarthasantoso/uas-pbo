# -*- coding: utf-8 -*-
from dashboard.dashboard_supervisor import Ui_MainWindow as UiDashboard
from models.makanan_hewan import MakananHewan
from PyQt5.QtWidgets import QMessageBox
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
        def setupUi(self, MainWindow):
                MainWindow.setObjectName("MainWindow")
                MainWindow.resize(800, 600)
                self.centralwidget = QtWidgets.QWidget(MainWindow)
                self.centralwidget.setObjectName("centralwidget")

                # ===== UI LABEL DAN INPUT =====
                self.label = QtWidgets.QLabel(self.centralwidget)
                self.label.setGeometry(QtCore.QRect(180, 20, 471, 51))
                font = QtGui.QFont(); font.setPointSize(18); font.setBold(True)
                self.label.setFont(font)
                self.label.setObjectName("label")

                self.label_2 = QtWidgets.QLabel(self.centralwidget)
                self.label_2.setGeometry(QtCore.QRect(170, 110, 55, 16))
                font = QtGui.QFont(); font.setPointSize(11)
                self.label_2.setFont(font)
                self.label_2.setObjectName("label_2")

                self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit.setGeometry(QtCore.QRect(260, 100, 291, 41))
                self.lineEdit.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit.setObjectName("lineEdit")  # ID

                self.label_3 = QtWidgets.QLabel(self.centralwidget)
                self.label_3.setGeometry(QtCore.QRect(150, 160, 55, 16))
                self.label_3.setFont(QtGui.QFont("Arial", 11))
                self.label_3.setObjectName("label_3")

                self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_2.setGeometry(QtCore.QRect(260, 150, 291, 41))
                self.lineEdit_2.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit_2.setObjectName("lineEdit_2")  # Nama

                self.label_4 = QtWidgets.QLabel(self.centralwidget)
                self.label_4.setGeometry(QtCore.QRect(160, 210, 55, 16))
                self.label_4.setFont(QtGui.QFont("Arial", 11))
                self.label_4.setObjectName("label_4")

                self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_3.setGeometry(QtCore.QRect(260, 200, 291, 41))
                self.lineEdit_3.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit_3.setObjectName("lineEdit_3")  # Stok

                self.label_5 = QtWidgets.QLabel(self.centralwidget)
                self.label_5.setGeometry(QtCore.QRect(150, 250, 51, 31))
                self.label_5.setFont(QtGui.QFont("Arial", 11))
                self.label_5.setObjectName("label_5")

                self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_4.setGeometry(QtCore.QRect(260, 250, 291, 41))
                self.lineEdit_4.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit_4.setObjectName("lineEdit_4")  # Harga

                self.label_6 = QtWidgets.QLabel(self.centralwidget)
                self.label_6.setGeometry(QtCore.QRect(100, 300, 101, 41))
                self.label_6.setFont(QtGui.QFont("Arial", 11))
                self.label_6.setObjectName("label_6")

                self.lineEdit_5 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_5.setGeometry(QtCore.QRect(260, 300, 291, 41))
                self.lineEdit_5.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit_5.setObjectName("lineEdit_5")  # Jenis Hewan

                self.label_7 = QtWidgets.QLabel(self.centralwidget)
                self.label_7.setGeometry(QtCore.QRect(120, 350, 101, 41))
                self.label_7.setFont(QtGui.QFont("Arial", 11))
                self.label_7.setObjectName("label_7")

                self.lineEdit_6 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_6.setGeometry(QtCore.QRect(260, 350, 291, 41))
                self.lineEdit_6.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit_6.setObjectName("lineEdit_6")  # Masa Exp

                self.label_8 = QtWidgets.QLabel(self.centralwidget)
                self.label_8.setGeometry(QtCore.QRect(80, 400, 121, 41))
                self.label_8.setFont(QtGui.QFont("Arial", 11))
                self.label_8.setObjectName("label_8")

                self.lineEdit_7 = QtWidgets.QLineEdit(self.centralwidget)
                self.lineEdit_7.setGeometry(QtCore.QRect(260, 400, 291, 41))
                self.lineEdit_7.setFont(QtGui.QFont("Arial", 12))
                self.lineEdit_7.setObjectName("lineEdit_7")  # Jenis Makanan

                # ===== BUTTONS =====
                self.pushButton = QtWidgets.QPushButton(self.centralwidget)
                self.pushButton.setGeometry(QtCore.QRect(110, 470, 191, 51))
                self.pushButton.setFont(QtGui.QFont("Arial", 11))
                self.pushButton.setObjectName("pushButton")

                self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
                self.pushButton_2.setGeometry(QtCore.QRect(360, 470, 191, 51))
                self.pushButton_2.setFont(QtGui.QFont("Arial", 11))
                self.pushButton_2.setObjectName("pushButton_2")

                # Tambahkan di setupUi()
                self.label_kategori = QtWidgets.QLabel(self.centralwidget)
                self.label_kategori.setGeometry(QtCore.QRect(180, 440, 100, 30))
                self.label_kategori.setFont(QtGui.QFont("Arial", 11))
                self.label_kategori.setText("Kategori")
                self.label_kategori.setObjectName("label_kategori")

                self.comboBox_kategori = QtWidgets.QComboBox(self.centralwidget)
                self.comboBox_kategori.setGeometry(QtCore.QRect(300, 440, 291, 41))
                self.comboBox_kategori.setFont(QtGui.QFont("Arial", 12))
                self.comboBox_kategori.addItems(["Makanan Hewan", "Aksesoris Hewan"])
                self.comboBox_kategori.setObjectName("comboBox_kategori")

                MainWindow.setCentralWidget(self.centralwidget)

                self.retranslateUi(MainWindow)
                QtCore.QMetaObject.connectSlotsByName(MainWindow)

                # === EVENT ON KLIK INSERT ===
                self.pushButton.clicked.connect(self.insertData)
                self.pushButton_2.clicked.connect(self.backToDashboard)

        def insertData(self):
                id_produk = self.lineEdit.text()
                if not id_produk:
                        raise ValueError("ID harus diisi!")
                nama = self.lineEdit_2.text()
                harga = self.lineEdit_4.text()
                stok = self.lineEdit_3.text()
                jenis_hewan = self.lineEdit_5.text()
                kategori = self.comboBox_kategori.currentText()
                masa_exp = self.lineEdit_6.text()
                jenis_makanan = self.lineEdit_7.text()


                try:
                        makanan = MakananHewan(id_produk, nama, harga, stok, jenis_hewan, kategori, masa_exp, jenis_makanan)
                        makanan.insert()  # ⬅️ cukup ini, tidak perlu query lagi

                        QMessageBox.information(None, "Success", "Data berhasil ditambahkan!")

                        # Clear input
                        self.lineEdit.clear()
                        self.lineEdit_2.clear()
                        self.lineEdit_3.clear()
                        self.lineEdit_4.clear()
                        self.lineEdit_5.clear()
                        self.lineEdit_6.clear()
                        self.lineEdit_7.clear()

                except Exception as e:
                        QMessageBox.warning(None, "ERROR", str(e))

        def backToDashboard(self):
                from dashboard.dashboard_supervisor import Ui_MainWindow as UiDashboard
                self.dashboard_window = QtWidgets.QMainWindow()
                self.ui_dashboard = UiDashboard()
                self.ui_dashboard.setupUi(self.dashboard_window)
                self.dashboard_window.show()

                # Tutup window saat ini
                self.centralwidget.window().close()



        def retranslateUi(self, MainWindow):
                _translate = QtCore.QCoreApplication.translate
                MainWindow.setWindowTitle(_translate("MainWindow", "Input Makanan Hewan"))
                self.label.setText(_translate("MainWindow", "INSERT MAKANAN HEWAN"))
                self.label_2.setText(_translate("MainWindow", "ID"))
                self.label_3.setText(_translate("MainWindow", "Nama"))
                self.label_4.setText(_translate("MainWindow", "Stok"))
                self.label_5.setText(_translate("MainWindow", "Harga"))
                self.label_6.setText(_translate("MainWindow", "Jenis Hewan"))
                self.label_7.setText(_translate("MainWindow", "Masa Exp"))
                self.label_8.setText(_translate("MainWindow", "Jenis Makanan"))
                self.pushButton.setText(_translate("MainWindow", "Insert"))
                self.pushButton_2.setText(_translate("MainWindow", "Back"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())