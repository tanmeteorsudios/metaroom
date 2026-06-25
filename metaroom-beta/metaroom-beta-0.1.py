import sys
import socket
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QThread, pyqtSignal

SERVER_GAME = "127.0.0.1:5555"


class Receiver(QThread):
    msg = pyqtSignal(str)

    def __init__(self, sock):
        super().__init__()
        self.sock = sock

    def run(self):
        while True:
            try:
                data = self.sock.recv(1024).decode()
                self.msg.emit(data)
            except:
                break


class App(QWidget):
    def __init__(self):
        super().__init__()

        ip, port = SERVER_GAME.split(":")
        self.sock = socket.socket()
        self.sock.connect((ip, int(port)))

        self.setWindowTitle("Metaroom FULL")

        layout = QVBoxLayout()

        # LOGIN
        self.user = QLineEdit()
        self.passw = QLineEdit()
        self.passw.setEchoMode(QLineEdit.Password)

        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.login)

        # ROOMS
        self.rooms = QComboBox()
        self.rooms.addItems(["Genel", "Oyun"])

        self.join_btn = QPushButton("Join")
        self.join_btn.clicked.connect(self.join_room)

        # CHAT
        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.msg = QLineEdit()
        self.msg.returnPressed.connect(self.send_msg)

        # FRIEND
        self.friend = QLineEdit()
        self.friend.setPlaceholderText("Friend name")

        self.friend_btn = QPushButton("Add Friend")
        self.friend_btn.clicked.connect(self.add_friend)

        self.invite_btn = QPushButton("Invite")
        self.invite_btn.clicked.connect(self.invite)

        layout.addWidget(self.user)
        layout.addWidget(self.passw)
        layout.addWidget(self.login_btn)

        layout.addWidget(self.rooms)
        layout.addWidget(self.join_btn)

        layout.addWidget(self.chat)
        layout.addWidget(self.msg)

        layout.addWidget(self.friend)
        layout.addWidget(self.friend_btn)
        layout.addWidget(self.invite_btn)

        self.setLayout(layout)

        self.receiver = Receiver(self.sock)
        self.receiver.msg.connect(self.handle_msg)

    def login(self):
        self.sock.send(f"LOGIN|{self.user.text()}|{self.passw.text()}".encode())
        res = self.sock.recv(1024).decode()
        self.chat.append(res)

        if res == "OK":
            self.receiver.start()

    def join_room(self):
        self.sock.send(f"JOIN|{self.rooms.currentText()}".encode())

    def send_msg(self):
        self.sock.send(f"MSG|{self.msg.text()}".encode())
        self.msg.clear()

    def add_friend(self):
        self.sock.send(f"FRIEND|{self.friend.text()}".encode())

    def invite(self):
        self.sock.send(f"INVITE|{self.user.text()}|{self.friend.text()}|{self.rooms.currentText()}".encode())

    def handle_msg(self, m):
        if m.startswith("INVITE"):
            _, sender, room = m.split("|")

            r = QMessageBox.question(self, "Invite",
                                      f"{sender} invited you to {room}")

            if r == QMessageBox.Yes:
                self.sock.send(f"JOIN|{room}".encode())

        else:
            self.chat.append(m)


app = QApplication(sys.argv)
w = App()
w.show()
sys.exit(app.exec_())
