from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import Qt
from core import token_estimator


class TokenUsagePanel(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        self.label = QLabel()
        self.label.setFont(QFont("Courier", 10))
        self.label.setText("Token Usage: 0\nEstimated Cost: $0.00000")
        self.label.setStyleSheet("")  # Let theme handle color

        self.reset_button = QPushButton("Reset")
        self.reset_button.clicked.connect(self.reset)

        layout.addWidget(self.label)
        layout.addWidget(self.reset_button)

        self._tokens = 0
        self._cost = 0.0

    def update(self, prompt: str, model: str = "william-3.5"):
        self._tokens = token_estimator.estimate_tokens(prompt)
        self._cost = token_estimator.estimate_cost(self._tokens, model)

        self.label.setText(
            f"Model: {model}\n"
            f"Token Usage: {self._tokens}\n"
            f"Estimated Cost: ${self._cost:.5f}"
        )

    def reset(self):
        self._tokens = 0
        self._cost = 0.0
        self.label.setText("Token Usage: 0\nEstimated Cost: $0.00000")

    def apply_theme(self, theme: str):
        if theme == "dark":
            self.label.setStyleSheet("color: white;")
        else:
            self.label.setStyleSheet("color: black;")
