from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QPushButton, QHBoxLayout
from datetime import datetime
from core.logger import log

class DebugConsole(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        # Header with Clear button
        button_layout = QHBoxLayout()
        clear_btn = QPushButton("Clear Logs")
        clear_btn.clicked.connect(self.clear_logs)
        button_layout.addStretch()
        button_layout.addWidget(clear_btn)
        layout.addLayout(button_layout)

        # Console output
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        layout.addWidget(self.console)

    def write_log(self, message: str, level: str = "INFO"):
        """Display a timestamped log message."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        formatted = f"[{timestamp}] [{level}] {message}"
        self.console.append(log(formatted))
        self.console.moveCursor(self.console.textCursor().End)

    def clear_logs(self):
        """Clear the log window."""
        self.console.clear()
