from PyQt5.QtWidgets import QOpenGLWidget
from PyQt5.QtCore import Qt
from OpenGL.GL import *


class GLWorld(QOpenGLWidget):
    def __init__(self, net):
        super().__init__()
        self.net = net

        self.x = 0
        self.z = 5

        self.setFocusPolicy(Qt.StrongFocus)

    def initializeGL(self):
        glEnable(GL_DEPTH_TEST)
        glClearColor(0.15, 0.15, 0.2, 1)

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        glTranslatef(-self.x, 0, -self.z)

        # Zemin
        glBegin(GL_QUADS)
        glColor3f(0.2, 0.7, 0.2)
        glVertex3f(-10,0,-10)
        glVertex3f(10,0,-10)
        glVertex3f(10,0,10)
        glVertex3f(-10,0,10)
        glEnd()

        # Player
        glPushMatrix()
        glTranslatef(self.x, 0.5, self.z)
        glColor3f(1,0,0)
        self.cube()
        glPopMatrix()

    def cube(self):
        glBegin(GL_QUADS)

        glVertex3f(-0.3,-0.3,0.3)
        glVertex3f(0.3,-0.3,0.3)
        glVertex3f(0.3,0.3,0.3)
        glVertex3f(-0.3,0.3,0.3)

        glEnd()

    def keyPressEvent(self, e):
        speed = 0.3

        if e.key() == Qt.Key_W:
            self.z -= speed
        if e.key() == Qt.Key_S:
            self.z += speed
        if e.key() == Qt.Key_A:
            self.x -= speed
        if e.key() == Qt.Key_D:
            self.x += speed

        self.net.send(f"MOVE|{self.x}|0|{self.z}")
        self.update()
