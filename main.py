import sys

import requests

from PyQt6.QtCore import Qt, QPropertyAnimation, QPoint, QEasingCurve, QTimer
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWidgets import QApplication, QMainWindow, QProgressBar, QLabel, QGraphicsOpacityEffect, QVBoxLayout, \
    QWidget, QHBoxLayout

app = QApplication(sys.argv)

app.setStyle("Fusion")

window = QMainWindow()
window.setWindowFlags(
    Qt.WindowType.FramelessWindowHint |  # no border
    Qt.WindowType.WindowStaysOnTopHint | # always on top
    Qt.WindowType.Tool # doesnt show in taskbar
)

window.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)


def spawn_floating_text(parrent, text, start_pos):
    label = QLabel(text, parrent)
    label.setStyleSheet("""
    QLabel {
        color: #fff;
        font-size: 14px;
        font-weight: bold;
    }
    """)
    label.adjustSize()
    label.move(start_pos)
    label.show()

    opacity = QGraphicsOpacityEffect(label)
    label.setGraphicsEffect(opacity)

    move_anim = QPropertyAnimation(label, b"pos")
    move_anim.setDuration(800)
    move_anim.setStartValue(start_pos)
    move_anim.setEndValue(start_pos - QPoint(0, 25))
    move_anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    fade_anim = QPropertyAnimation(opacity, b"opacity")
    fade_anim.setDuration(800)
    fade_anim.setStartValue(1.0)
    fade_anim.setEndValue(0.0)

    fade_anim.finished.connect(label.deleteLater)

    label.move_anim = move_anim
    label.fade_anim = fade_anim

    move_anim.start()
    fade_anim.start()


#make window transparent


window.setFixedSize(300, 75)

container = QWidget()




percentage = 50
user_id = "jan"
token = "fb5c2092-76f7-4691-8a28-cc88bebbe8e4"
goal = "5" # In hours

text1 = QLabel(window)
text1.setText(f"{percentage}%")

text2 = QLabel(window)
text2.setText("35.2/75h")
text2.pos = ()

progress = QProgressBar()

progress.setMaximum(100)
progress.setValue(percentage)
progress.setFixedSize(250, 10)
progress.setTextVisible(False)


label_layout = QHBoxLayout()
label_layout.setContentsMargins(0, 0, 0, 0)
label_layout.addWidget(text1, alignment=Qt.AlignmentFlag.AlignLeft)
label_layout.addWidget(text2, alignment=Qt.AlignmentFlag.AlignRight)

layout = QVBoxLayout(container)
layout.setContentsMargins(0, 0, 0, 0)
layout.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignBottom)



layout.addWidget(progress)
layout.addLayout(label_layout)



def fetch_data():
    print("yes very important data")
    spawn_floating_text(window, "+0.45%", QPoint(50, 30))

    headers = {
        "Authorization": f"Bearer {token}",
    }

    r = requests.get(f"https://hackatime.hackclub.com/api/hackatime/v1/users/{user_id}/statusbar/today", headers=headers )

    print(r.json())

    data = r.json()["data"]




fetch_timer = QTimer()
fetch_timer.timeout.connect(fetch_data)
fetch_timer.start(30000)

window.setCentralWidget(container)

#put it above taskbar
screen = app.primaryScreen()
rect = screen.availableGeometry()
x = rect.right() - window.width() - 10
y  = rect.bottom() - window.height() - 10
window.move(x, y)

window.show()
sys.exit(app.exec())