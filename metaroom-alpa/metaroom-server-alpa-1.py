import sys
from PyQt5.QtWidgets import *

# --- Fake server state ---
accounts = {"ABC": "1234", "METE": "pass"}
banned = set()
rooms = {"Genel": {}, "Oyun": {}}


class AdminPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Metaroom Admin Panel(resmi fake)")
        self.setGeometry(200, 200, 600, 400)

        layout = QHBoxLayout()

        # --- SOL PANEL ---
        left = QVBoxLayout()

        self.user_list = QListWidget()
        self.refresh_users()

        btn_add = QPushButton("Kullanıcı Ekle")
        btn_add.clicked.connect(self.add_user)

        btn_ban = QPushButton("Kullanıcı Banla")
        btn_ban.clicked.connect(self.ban_user)

        left.addWidget(QLabel("Kullanıcılar"))
        left.addWidget(self.user_list)
        left.addWidget(btn_add)
        left.addWidget(btn_ban)

        # --- ORTA ---
        center = QVBoxLayout()

        self.room_list = QListWidget()
        self.refresh_rooms()

        btn_del_room = QPushButton("Odayı Sil")
        btn_del_room.clicked.connect(self.delete_room)

        center.addWidget(QLabel("Odalar"))
        center.addWidget(self.room_list)
        center.addWidget(btn_del_room)

        layout.addLayout(left, 2)
        layout.addLayout(center, 2)

        self.setLayout(layout)

    # ---------------- USERS ----------------

    def refresh_users(self):
        self.user_list.clear()
        for u in accounts:
            status = " (BAN)" if u in banned else ""
            self.user_list.addItem(u + status)

    def add_user(self):
        name, ok = QInputDialog.getText(self, "Kullanıcı", "İsim:")
        if not ok or not name:
            return

        pwd, ok = QInputDialog.getText(self, "Şifre", "Şifre:")
        if not ok:
            return

        accounts[name] = pwd
        self.refresh_users()

    def ban_user(self):
        item = self.user_list.currentItem()
        if not item:
            return

        name = item.text().split()[0]
        banned.add(name)
        self.refresh_users()

    # ---------------- ROOMS ----------------

    def refresh_rooms(self):
        self.room_list.clear()
        self.room_list.addItems(rooms.keys())

    def delete_room(self):
        item = self.room_list.currentItem()
        if not item:
            return

        room = item.text()
        if room in rooms:
            del rooms[room]
        self.refresh_rooms()


app = QApplication(sys.argv)
win = AdminPanel()
win.show()
sys.exit(app.exec_())
