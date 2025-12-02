# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_KategoriInsert(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # LABEL
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(250, 50, 321, 51))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setObjectName("label")

        # TOMBOL MAKANAN HEWAN
        self.pushButtonMakanan = QtWidgets.QPushButton(self.centralwidget)
        self.pushButtonMakanan.setGeometry(QtCore.QRect(150, 200, 251, 101))
        font.setPointSize(11)
        self.pushButtonMakanan.setFont(font)
        self.pushButtonMakanan.setStyleSheet("""
            background: qlineargradient(
                x1:0, y1:0, x2:1, y2:1,
                stop:0 #d9d9d9,
                stop:1 #bfbfbf
            );
            color: black;
            border-radius: 8px;
        """)
        self.pushButtonMakanan.setObjectName("pushButtonMakanan")

        # TOMBOL AKSESORIS HEWAN
        self.pushButtonAksesoris = QtWidgets.QPushButton(self.centralwidget)
        self.pushButtonAksesoris.setGeometry(QtCore.QRect(400, 200, 251, 101))
        self.pushButtonAksesoris.setFont(font)
        self.pushButtonAksesoris.setStyleSheet("""
            background: qlineargradient(
                x1:0, y1:0, x2:1, y2:1,
                stop:0 #d9d9d9,
                stop:1 #bfbfbf
            );
            color: black;
            border-radius: 8px;
        """)
        self.pushButtonAksesoris.setObjectName("pushButtonAksesoris")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # CONNECT BUTTONS
        self.pushButtonMakanan.clicked.connect(self.openFormMakanan)
        self.pushButtonAksesoris.clicked.connect(self.openFormAksesoris)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Kategori Insert"))
        self.label.setText(_translate("MainWindow", "Pilih Kategori Produk"))
        self.pushButtonMakanan.setText(_translate("MainWindow", "Makanan Hewan"))
        self.pushButtonAksesoris.setText(_translate("MainWindow", "Aksesoris Hewan"))

    # BUKA FORM MAKANAN HEWAN
    def openFormMakanan(self):
        from ui.insert_makanan_hewan import Ui_MainWindow as UiMakanan
        self.window = QtWidgets.QMainWindow()
        self.ui = UiMakanan()
        self.ui.setupUi(self.window)
        self.window.show()
        self.centralwidget.window().hide()  # hide kategori

    # BUKA FORM AKSESORIS HEWAN
    def openFormAksesoris(self):
        from ui.insert_aksesoris_hewan import Ui_MainWindow as UiAksesoris
        self.window = QtWidgets.QMainWindow()
        self.ui = UiAksesoris()
        self.ui.setupUi(self.window)
        self.window.show()
        self.centralwidget.window().hide()  # hide kategori


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_KategoriInsert()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
