import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QListWidget,
    QTextEdit, QLineEdit, QPushButton, QLabel, QMessageBox, QInputDialog
)

# --- Fake veri ---
MY_ID = "ABC123"

friends = []
requests = ["XYZ999"]  # demo için hazır istek
current_room = "Genel"

rooms = ["Genel", "Oyun", "Sohbet"]


class MetaRoom(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Metaroom Demo 1.0")
        self.setGeometry(100, 100, 800, 500)

        main_layout = QHBoxLayout()

        # --- SOL: Odalar ---
        self.room_list = QListWidget()
        self.room_list.addItems(rooms)
        self.room_list.currentTextChanged.connect(self.change_room)
        main_layout.addWidget(self.room_list, 1)

        # --- ORTA: Chat ---
        chat_layout = QVBoxLayout()
        self.room_label = QLabel(f"Oda: {current_room}")
        self.chat_box = QTextEdit()
        self.chat_box.setReadOnly(True)

        self.msg_input = QLineEdit()
        self.msg_input.setPlaceholderText("Mesaj yaz...")
        self.msg_input.returnPressed.connect(self.send_message)

        chat_layout.addWidget(self.room_label)
        chat_layout.addWidget(self.chat_box)
        chat_layout.addWidget(self.msg_input)

        main_layout.addLayout(chat_layout, 3)

        # --- SAĞ: Arkadaşlar ---
        right_layout = QVBoxLayout()

        self.friend_list = QListWidget()
        self.refresh_friends()

        add_btn = QPushButton("Arkadaş Ekle")
        add_btn.clicked.connect(self.add_friend)

        req_btn = QPushButton("İstekleri Gör")
        req_btn.clicked.connect(self.show_requests)

        invite_btn = QPushButton("Davet Et")
        invite_btn.clicked.connect(self.invite_friend)

        right_layout.addWidget(QLabel("Arkadaşlar"))
        right_layout.addWidget(self.friend_list)
        right_layout.addWidget(add_btn)
        right_layout.addWidget(req_btn)
        right_layout.addWidget(invite_btn)

        main_layout.addLayout(right_layout, 1)

        self.setLayout(main_layout)

    # --- Fonksiyonlar ---

    def change_room(self, room):
        global current_room
        current_room = room
        self.room_label.setText(f"Oda: {room}")
        self.chat_box.append(f"--- {room} odasına geçtin ---")

    def send_message(self):
        msg = self.msg_input.text()
        if msg:
            self.chat_box.append(f"[{MY_ID[:3]}]: {msg}")
            self.msg_input.clear()

    def add_friend(self):
        text, ok = QInputDialog.getText(self, "Arkadaş Ekle", "ID gir:")
        if ok and text:
            QMessageBox.information(self, "İstek Gönderildi", f"{text} kullanıcısına istek gönderildi (demo)")

    def show_requests(self):
        global requests, friends
        if not requests:
            QMessageBox.information(self, "İstekler", "İstek yok")
            return

        for req in requests[:]:
            reply = QMessageBox.question(self, "Arkadaş İsteği",
                                         f"{req} seni eklemek istiyor\nKabul edilsin mi?",
                                         QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                friends.append(req)
            requests.remove(req)

        self.refresh_friends()

    def refresh_friends(self):
        self.friend_list.clear()
        self.friend_list.addItems(friends)

    def invite_friend(self):
        selected = self.friend_list.currentItem()
        if not selected:
            QMessageBox.warning(self, "Hata", "Arkadaş seç")
            return

        friend = selected.text()

        # FAKE popup (karşı taraf gibi)
        reply = QMessageBox.question(self, "Davet",
                                     f"{friend} kullanıcısını {current_room} odasına davet ettin\n(kabul etsin mi? - demo)",
                                     QMessageBox.Yes | QMessageBox.No)

        if reply == QMessageBox.Yes:
            QMessageBox.information(self, "Kabul edildi", f"{friend} odaya katıldı (demo)")
            self.chat_box.append(f"*** {friend} odaya katıldı ***")
        else:
            QMessageBox.information(self, "Reddedildi", f"{friend} daveti reddetti")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MetaRoom()
    window.show()
    sys.exit(app.exec_())
