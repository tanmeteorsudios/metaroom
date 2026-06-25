import sys, socket
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt

from gl_world import GLWorld

SERVER = "192.168.1.126"


# ---------------- NETWORK ----------------
class Net:
    def __init__(self):
        ip, port = SERVER.split(":")
        self.s = socket.socket()
        self.s.connect((ip, int(port)))

    def send(self, msg):
        self.s.send(msg.encode())


# ---------------- APP ----------------
class App(QWidget):
    def __init__(self):
        super().__init__()

        self.net = Net()

        self.setWindowTitle("Metaroom")

        self.stack = QVBoxLayout()

        # ================= LOGIN =================
        self.login_screen = QWidget()
        l = QVBoxLayout()

        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")

        self.passw = QLineEdit()
        self.passw.setEchoMode(QLineEdit.Password)

        btn = QPushButton("Giriş Yap")
        btn.clicked.connect(self.login)

        l.addWidget(QLabel("LOGIN"))
        l.addWidget(self.user)
        l.addWidget(self.passw)
        l.addWidget(btn)

        self.login_screen.setLayout(l)

        # ================= MAIN MENU =================
        self.menu = QWidget()
        m = QVBoxLayout()

        self.btn_game1 = QPushButton("Oyun 1 - 3D World")
        self.btn_game1.clicked.connect(self.open_game1)

        self.btn_friends = QPushButton("Arkadaşlar (dummy)")
        self.btn_exit = QPushButton("Çıkış")

        m.addWidget(QLabel("ANA MENÜ"))
        m.addWidget(self.btn_game1)
        m.addWidget(self.btn_friends)
        m.addWidget(self.btn_exit)

        self.menu.setLayout(m)
        self.menu.hide()

        # ================= GAME =================
        self.game = GLWorld(self.net)
        self.game.hide()

        # stack
        self.stack.addWidget(self.login_screen)
        self.stack.addWidget(self.menu)
        self.stack.addWidget(self.game)

        self.setLayout(self.stack)

    # ---------------- LOGIN ----------------
    def login(self):
        self.net.send(f"LOGIN|{self.user.text()}|1234")

        self.login_screen.hide()
        self.menu.show()

    # ---------------- MENU ----------------
    def open_game1(self):
        self.menu.hide()
        self.game.show()
        self.game.setFocus()


app = QApplication(sys.argv)
w = App()
w.show()
sys.exit(app.exec_())
