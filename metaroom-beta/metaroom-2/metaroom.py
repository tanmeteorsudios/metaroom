import sys
from PyQt5.QtWidgets import *
from gl_widget import GLWidget


class App(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Metaroom 3D")

        layout = QHBoxLayout()

        # 3D VIEW
        self.gl = GLWidget()
        self.gl.setFocusPolicy(True)
        self.gl.setFocus()

        # UI PANEL
        panel = QVBoxLayout()

        self.label = QLabel("WASD ile hareket")

        panel.addWidget(self.label)

        layout.addWidget(self.gl, 4)
        layout.addLayout(panel, 1)

        self.setLayout(layout)


app = QApplication(sys.argv)
w = App()
w.show()
sys.exit(app.exec_())
