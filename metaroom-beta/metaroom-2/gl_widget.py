from PyQt5.QtWidgets import QOpenGLWidget
from PyQt5.QtCore import Qt
from OpenGL.GL import *

class GLWidget(QOpenGLWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.x = 0
        self.z = 0

    def initializeGL(self):
        glClearColor(0.1, 0.1, 0.1, 1)

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glLoadIdentity()

        # Zemin
        glBegin(GL_QUADS)
        glColor3f(0.2, 0.6, 0.2)
        glVertex3f(-5, 0, -5)
        glVertex3f(5, 0, -5)
        glVertex3f(5, 0, 5)
        glVertex3f(-5, 0, 5)
        glEnd()

        # Oyuncu (küp)
        glPushMatrix()
        glTranslatef(self.x, 0.5, self.z)
        glColor3f(0.8, 0.2, 0.2)

        self.draw_cube()
        glPopMatrix()

    def draw_cube(self):
        glBegin(GL_QUADS)

        # front
        glVertex3f(-0.2, -0.2, 0.2)
        glVertex3f(0.2, -0.2, 0.2)
        glVertex3f(0.2, 0.2, 0.2)
        glVertex3f(-0.2, 0.2, 0.2)

        # back
        glVertex3f(-0.2, -0.2, -0.2)
        glVertex3f(0.2, -0.2, -0.2)
        glVertex3f(0.2, 0.2, -0.2)
        glVertex3f(-0.2, 0.2, -0.2)

        glEnd()

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_W:
            self.z -= 0.2
        if e.key() == Qt.Key_S:
            self.z += 0.2
        if e.key() == Qt.Key_A:
            self.x -= 0.2
        if e.key() == Qt.Key_D:
            self.x += 0.2

        self.update()
