# Aleksey Kunko
# Github link:

import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QSlider,
    QVBoxLayout, QHBoxLayout, QMainWindow, QAction)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap, QPainter, QColor

class SpriteDisplay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_frame = None
        self.setStyleSheet("background-color: black;")
        self.setAutoFillBackground(True)

    def update_frame(self, pixmap):
        self.current_frame = pixmap
        self.repaint()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("black"))

        if self.current_frame:
            painter.drawPixmap(0, 0, self.current_frame)

class SpritePreviewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sprite Previewer")

        self.frame_width = 512
        self.frame_height = 256
        self.columns = 3
        self.total_frames = 6
        self.current_index = 0

        self.sprite_sheet = QPixmap("sprites/cat_sprite_sheet.png")

        self.frames = []
        for i in range(self.total_frames):
            rect = ( (i % self.columns) * self.frame_width, (i // self.columns) * self.frame_height,
                     self.frame_width, self.frame_height )
            frame = self.sprite_sheet.copy(*rect)
            self.frames.append(frame)

        self.timer = QTimer()
        self.timer.timeout.connect(self.next_frame)

        self.setup_ui()
        self.setup_menu()
        self.update_image()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.display = SpriteDisplay()
        self.display.setFixedSize(self.frame_width, self.frame_height)

        self.fps_label = QLabel("Frames Per Second")
        self.fps_value_label = QLabel("10")

        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(1, 100)
        self.slider.setValue(10)

        self.slider.setTickPosition(QSlider.TicksBelow)
        self.slider.setTickInterval(10)

        self.slider.valueChanged.connect(self.update_fps)

        self.button = QPushButton("Start")
        self.button.clicked.connect(self.toggle_animation)

        fps_layout = QHBoxLayout()
        fps_layout.addWidget(self.fps_label)
        fps_layout.addWidget(self.fps_value_label)

        layout.addWidget(self.display, alignment=Qt.AlignCenter)
        layout.addLayout(fps_layout)
        layout.addWidget(self.slider)
        layout.addWidget(self.button)
        central.setLayout(layout)

    def update_image(self):
        if self.frames:
            self.display.update_frame(self.frames[self.current_index])

    def next_frame(self):
        self.current_index = (self.current_index + 1) % self.total_frames
        self.update_image()

    def update_fps(self, value):
        self.fps_value_label.setText(str(value))
        if self.timer.isActive():
            self.timer.start(int(1000 / value))

    def toggle_animation(self):
        if not self.timer.isActive():
            fps = self.slider.value()
            self.timer.start(int(1000 / fps))
            self.button.setText("Stop")
        else:
            self.stop_animation()

    def stop_animation(self):
        self.timer.stop()
        self.button.setText("Start")

    def setup_menu(self):
        menu = self.menuBar()
        file_menu = menu.addMenu("File")

        pause_action = QAction("Pause", self)
        pause_action.triggered.connect(self.stop_animation)
        file_menu.addAction(pause_action)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps)

    window = SpritePreviewer()
    window.show()
    sys.exit(app.exec_())
