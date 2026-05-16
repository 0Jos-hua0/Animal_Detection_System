import sys
import cv2
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt5.QtGui import QImage, QPixmap, QPalette, QBrush
from PyQt5.QtCore import Qt, QTimer
from animal_detection import AnimalDetector  # Your own module
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QComboBox
from PyQt5.QtWidgets import QInputDialog
from PyQt5.QtWidgets import QMenu
from PyQt5.QtCore import QSize





class AnimalDetectorGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(" Animal Detector")
        self.setFixedSize(900, 675)
        self.setWindowIcon(QIcon("icon.ico"))

        self.detector = AnimalDetector(self.set_warning)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.selected_camera_url = None

        self.init_ui()
        self.set_background("bg.jpg")  # background image (must exist)

    def set_background(self, image_path):
        palette = QPalette()
        pixmap = QPixmap(image_path).scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
        palette.setBrush(QPalette.Window, QBrush(pixmap))
        self.setPalette(palette)

    def init_ui(self):
        layout = QVBoxLayout()
        # Top bar layout to hold the camera selector
        
                # Create a horizontal top bar layout
        top_bar = QHBoxLayout()
        left_spacer = QWidget()
        left_spacer.setFixedWidth(235)
        top_bar.addWidget(left_spacer)
        # Title
        title = QLabel("Animal Detection System")
        title.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        title.setFixedHeight(60)
        title.setStyleSheet("""
            color: #996515;
            font-size: 28px;
            font-family: 'Georgia';
            font-weight: bold;
            padding: 10px;
            border-radius: 10px;
            background-color: rgba(255, 255, 255, 0.6);
        """)
        top_bar.addWidget(title)

        # Spacer to push the dropdown to the right
        top_bar.addStretch()

        # Camera selector dropdown
        self.camera_button = QPushButton()
        self.camera_button.setIcon(QIcon("camera.png"))  # Replace with your icon path if needed
        self.camera_button.setIconSize(QSize(48, 48))
        self.camera_button.setFixedSize(60, 60)
        self.camera_button.setFlat(True)
        self.camera_button.setStyleSheet("border: none; background: transparent;")

        # Create a dropdown menu
        self.camera_menu = QMenu()
        self.camera_button.setMenu(self.camera_menu)

        # Detect and populate camera options
        self.detect_available_cameras()

        top_bar.addWidget(self.camera_button)

        # Add the combined top bar to the main layout
        layout.addLayout(top_bar)

        # continue with the rest of the widgets...
        self.setLayout(layout)
 # ⬅️ Important to attach the layout to the window



        # Camera display
        self.video_label = QLabel()
        self.video_label.setFixedSize(700, 450)
        self.video_label.setStyleSheet("background-color: rgba(255,255,255,0.2); border: 2px solid #ccc;")
        layout.addWidget(self.video_label, alignment=Qt.AlignCenter)

        # Warning Label
        self.warning_label = QLabel("")
        self.warning_label.setAlignment(Qt.AlignCenter)
        self.warning_label.setStyleSheet("color: red; font-weight: bold;")
        layout.addWidget(self.warning_label)

        button_layout = QHBoxLayout()


        # Start / Stop buttons
        self.start_btn = QPushButton("Start Detection")
        self.start_btn.setObjectName("startBtn")
        self.start_btn.clicked.connect(self.start_detection)
        button_layout.addWidget(self.start_btn)

        self.stop_btn = QPushButton("Stop Detection")
        self.stop_btn.setObjectName("stopBtn")
        self.stop_btn.clicked.connect(self.stop_detection)
        button_layout.addWidget(self.stop_btn)
        
        layout.addLayout(button_layout)

        # Email input
        email_layout = QHBoxLayout()
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter Gmail address")
        self.email_input.setStyleSheet("padding: 8px; border-radius: 5px;")
        email_layout.addWidget(self.email_input)

        self.update_btn = QPushButton("Update Email")
        self.update_btn.setObjectName("updateBtn")
        self.update_btn.clicked.connect(self.update_email)
        email_layout.addWidget(self.update_btn)
        layout.addLayout(email_layout)

        

    

    

    




    def start_detection(self):
        try:
            email = self.email_input.text().strip()
            if email:
                self.detector.set_receiver_email(email)

            # Handle camera input dynamically
            if hasattr(self, 'selected_camera_url') and self.selected_camera_url:
                if str(self.selected_camera_url).startswith("Camera"):
                    cam_index = int(self.selected_camera_url.split()[-1])
                    self.detector.set_camera(cam_index)
                else:
                    self.detector.set_camera(self.selected_camera_url)
            else:
                self.detector.set_camera(0)  # fallback to default

            self.detector.start()
            self.timer.start(30)
            self.warning_label.setText("Detection started")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Start failed: {str(e)}")


    def detect_available_cameras(self, max_tested=5):
    # Search for physical USB/web cameras
        for i in range(max_tested):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                action = self.camera_menu.addAction(f"Camera {i}")
                action.triggered.connect(lambda checked, idx=i: self.handle_camera_selection(f"Camera {idx}"))
                cap.release()
    # Add 'Custom URL...' option at the end
        self.camera_menu.addSeparator()
        self.camera_menu.addAction("Enter Custom URL...", lambda: self.handle_camera_selection("Enter Custom URL..."))
    
    def handle_camera_selection(self, text):
        if text == "Enter Custom URL...":
            dialog = QInputDialog(self)
            dialog.setWindowTitle("Enter Camera Wifi Stream URL")
            dialog.setLabelText("Wireless Camera URL:")
            dialog.setInputMode(QInputDialog.TextInput)
            dialog.resize(400, 150)

            # Apply custom stylesheet
            dialog.setStyleSheet("""
                QInputDialog {
                    background-color: qlineargradient(
                    spread:pad, x1:0, y1:0, x2:1, y2:1,
                    stop:0   #2e8b57,   /* green */
                    stop:0.5 #42a5f5,   /* blue */
                    stop:1   #ab47bc    /* purple */
                    

                    );
                    border-radius: 10px;
                    font-family: 'Segoe UI';
                    font-size: 14px;
                }
                QLabel {
                    color: #6a1b9a;
                    font-weight: bold;
                }
                QLineEdit {
                    padding: 5px;
                    border-radius: 5px;
                    border: 1px solid #4caf50;
                }
                QPushButton {
                    background-color: #66bb6a;
                    color: white;
                    padding: 6px 12px;
                    border-radius: 5px;
                }
                QPushButton:hover {
                    background-color: #81c784;
                }
            """)

            if dialog.exec_() == QInputDialog.Accepted:
                url = dialog.textValue()
                if url:
    # Check if the URL is already in the menu
                    existing_actions = [action.text() for action in self.camera_menu.actions()]
                    if url not in existing_actions:
                        action = self.camera_menu.addAction(url)
                        action.triggered.connect(lambda _, u=url: self.handle_camera_selection(u))

                    self.selected_camera_url = url  # store selected URL
                    self.warning_label.setText(f"Selected custom camera: {url}")
            else:
                self.selected_camera_url = text
                self.warning_label.setText(f"Selected: {text}")


    def stop_detection(self):
        self.timer.stop()
        if self.detector.running:
            self.detector.running = False
        self.video_label.clear()
        self.warning_label.setText("Detection stopped.")

    def update_frame(self):
        if self.detector.running:
            ret, frame = self.detector.cap.read()
            if ret:
                self.detector.detect_animals(frame)
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                height, width, channel = frame.shape
                step = channel * width
                q_img = QImage(frame.data, width, height, step, QImage.Format_RGB888)
                self.video_label.setPixmap(QPixmap.fromImage(q_img))

    def update_email(self):
        email = self.email_input.text().strip()
        if "@" in email and "." in email:
            self.detector.set_receiver_email(email)
            QMessageBox.information(self, "Updated", f"Email set to: {email}")
        else:
            QMessageBox.warning(self, "Invalid", "Please enter a valid Gmail address.")

    def set_warning(self, message):
        self.warning_label.setText(message)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    

    



    window = AnimalDetectorGUI()
    window.show()
    sys.exit(app.exec_())
