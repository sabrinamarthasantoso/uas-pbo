# -*- coding: utf-8 -*-

from models.User import User
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        self.main_window = MainWindow
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Judul
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(270, 70, 241, 31))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)

        # Label Username
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(150, 220, 81, 41))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.label_2.setFont(font)

        # Label Password
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(150, 270, 81, 41))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.label_3.setFont(font)

        # Input Username
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(280, 220, 291, 41))
        self.lineEdit.setFont(QtGui.QFont("Arial", 10))
        self.lineEdit.setStyleSheet("""
            QLineEdit {
                background-color: #FFFFFF;
                color: #333333;
                border: 2px solid #555555;
                border-radius: 6px;
                padding: 4px;
            }
            QLineEdit:focus {
                border: 2px solid #333333;
            }
        """)

        # Input Password
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(280, 270, 291, 41))
        self.lineEdit_2.setFont(QtGui.QFont("Arial", 10))
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit_2.setStyleSheet("""
            QLineEdit {
                background-color: #FFFFFF;
                color: #333333;
                border: 2px solid #555555;
                border-radius: 6px;
                padding: 4px;
            }
            QLineEdit:focus {
                border: 2px solid #333333;
            }
        """)

        # Tombol Login (dipindah naik)
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(180, 330, 271, 41))
        self.pushButton.setFont(QtGui.QFont("Arial", 11))
        self.pushButton.setStyleSheet("""
            QPushButton {
                background-color: #444444;
                color: white;
                border-radius: 8px;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background-color: #333333;
            }
            QPushButton:pressed {
                background-color: #222222;
            }
        """)

        MainWindow.setCentralWidget(self.centralwidget)
        MainWindow.setMenuBar(QtWidgets.QMenuBar(MainWindow))
        MainWindow.setStatusBar(QtWidgets.QStatusBar(MainWindow))

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # Event klik login
        self.pushButton.clicked.connect(self.login)
        self.lineEdit_2.returnPressed.connect(self.login)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Form Login"))
        self.label.setText(_translate("MainWindow", "FORM LOGIN"))
        self.label_2.setText(_translate("MainWindow", "Username"))
        self.label_3.setText(_translate("MainWindow", "Password"))
        self.pushButton.setText(_translate("MainWindow", "Login"))

    # Proses Login
    def login(self):
        username = self.lineEdit.text()
        password = self.lineEdit_2.text()

        user = User(username, password)
        data = user.login()


        if data:
            if user.role == "admin":
                self.openDashboardAdmin()
                self.main_window.hide()

            elif user.role == "supervisor":
                self.openDashboardSupervisor()
                self.main_window.hide()

            else:  # role lain (kasir, user, dll)
                self.openDashboardKasir()
                self.main_window.hide()
        else:
            QtWidgets.QMessageBox.warning(None, "Login Gagal", "Username atau password salah!")

    def openDashboardAdmin(self):
        import dashboard.dashboard_admin as dashboard_admin
        self.window = QtWidgets.QMainWindow()
        self.ui = dashboard_admin.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()

    def openDashboardSupervisor(self):
        import dashboard.dashboard_supervisor as dashboard_Supervisor
        self.window = QtWidgets.QMainWindow()
        self.ui = dashboard_Supervisor.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()


# Run App
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
