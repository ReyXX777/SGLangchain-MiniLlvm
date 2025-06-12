import sys
from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow
from assets.styles.styles import get_dark_theme


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(get_dark_theme())

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
