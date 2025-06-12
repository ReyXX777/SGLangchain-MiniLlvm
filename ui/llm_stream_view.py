from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QPushButton, QHBoxLayout
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QClipboard
from PyQt5.QtWidgets import QApplication


class LLMStreamView(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        # Buttons for Copy / Clear
        button_layout = QHBoxLayout()
        self.clear_button = QPushButton("Clear")
        self.copy_button = QPushButton("Copy")
        self.clear_button.clicked.connect(self.clear_output)
        self.copy_button.clicked.connect(self.copy_output)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.copy_button)
        layout.addLayout(button_layout)

        # Output area
        self.output_box = QTextEdit()
        self.output_box.setReadOnly(True)
        layout.addWidget(self.output_box)

        # Streaming state
        self._streaming_text = ""
        self._stream_index = 0
        self._stream_timer = QTimer()
        self._stream_timer.timeout.connect(self._stream_step)

    def display_output(self, text: str):
        """Instantly display full output."""
        self.output_box.append(text)
        self.output_box.moveCursor(self.output_box.textCursor().End)

    def stream_output(self, full_text: str, delay: int = 5):
        """Simulate streaming output like token generation."""
        self._streaming_text = full_text
        self._stream_index = 0
        self._stream_timer.start(delay)

    def _stream_step(self):
        if self._stream_index < len(self._streaming_text):
            next_char = self._streaming_text[self._stream_index]
            self.output_box.insertPlainText(next_char)
            self._stream_index += 1
            self.output_box.moveCursor(self.output_box.textCursor().End)
        else:
            self._stream_timer.stop()

    def clear_output(self):
        self.output_box.clear()

    def copy_output(self):
        clipboard: QClipboard = QApplication.clipboard()
        clipboard.setText(self.output_box.toPlainText())
