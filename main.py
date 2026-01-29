import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWidgets import QApplication, QMainWindow

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowFlags(
    Qt.WindowType.FramelessWindowHint |  # no border
    Qt.WindowType.WindowStaysOnTopHint | # always on top
    Qt.WindowType.Tool # doesnt show in taskbar
)

#make window transparent
window.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

window.setFixedSize(300, 100)



#put it above taskbar
screen = app.primaryScreen()
rect = screen.availableGeometry()
x = rect.right() - window.width() - 10
y  = rect.bottom() - window.height() - 10
window.move(x, y)

window.show()
sys.exit(app.exec())