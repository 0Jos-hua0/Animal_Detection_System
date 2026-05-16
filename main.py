import sys
from PyQt5.QtWidgets import QApplication
from gui import AnimalDetectorGUI  # Make sure this matches the class name in GUI.py

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    app.setStyleSheet("""
                      
    QComboBox {
                border: none;
                border-radius: 20px;
                background-color: #4caf50;
                color: white;
                font-weight: bold;
                padding-left: 6px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: white;
                selection-background-color: #a5d6a7;
                border-radius: 8px;
                padding: 5px;
            }
                      
    QPushButton#startBtn {
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-weight: bold;
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #cddc39, stop:1 #2e7d32
        );
    }
    QPushButton#startBtn:hover {
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #dce775, stop:1 #1b5e20
        );
    }
    QPushButton#startBtn:pressed {
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #aed581, stop:1 #33691e
        );
    }

    QPushButton#stopBtn {
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-weight: bold;
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #ff1744, stop:1 #000000
        );
    }
    QPushButton#stopBtn:hover {
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #ff5252, stop:1 #212121
        );
    }
    QPushButton#stopBtn:pressed {
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #d50000, stop:1 #000000
        );
    }

    QPushButton#updateBtn {
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-weight: bold;
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #2196f3, stop:1 #9c27b0
        );
    }
    QPushButton#updateBtn:hover {
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #64b5f6, stop:1 #ba68c8
        );
    }
    QPushButton#updateBtn:pressed {
        background-color: qlineargradient(
            spread:pad, x1:0, y1:0, x2:1, y2:1,
            stop:0 #1e88e5, stop:1 #6a1b9a
        );
    }

    QLineEdit {
        padding: 8px;
        border-radius: 5px;
    }
""")
    
    
    window = AnimalDetectorGUI()
    window.show()
    sys.exit(app.exec_())
