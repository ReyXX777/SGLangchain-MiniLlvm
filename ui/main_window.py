from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QPushButton, QWidget, QSplitter, QHBoxLayout, QTreeWidgetItem
from ui.prompt_builder import PromptBuilder
from ui.llm_stream_view import LLMStreamView
from ui.function_trace_view import FunctionTraceView
from ui.token_usage_panel import TokenUsagePanel
from ui.debug_console import DebugConsole
from assets.styles import styles
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QTimer



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SGLang Desktop Playground")
        self.setWindowIcon(QIcon("assets/icons/app_icon.png"))
        self.snake_title_base = "SGLang Desktop Playground"
        self.snake_index = 0
        self.snake_timer = QTimer(self)
        self.snake_timer.timeout.connect(self.animate_snake_title)
        self.snake_timer.start(150)  # update every 150ms


        self.resize(1000, 700)
        self.current_theme = "dark"

        # Central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Theme toggle button
        self.theme_toggle_btn = QPushButton("Switch to Light Theme")
        self.theme_toggle_btn.clicked.connect(self.toggle_theme)

        theme_row = QHBoxLayout()
        theme_row.addStretch()
        theme_row.addWidget(self.theme_toggle_btn)
        layout.addLayout(theme_row)

        # Split view
        splitter = QSplitter()
        self.prompt_editor = PromptBuilder()
        self.output_view = LLMStreamView()
        self.trace_view = FunctionTraceView()

        splitter.addWidget(self.prompt_editor)
        splitter.addWidget(self.output_view)
        splitter.addWidget(self.trace_view)
        layout.addWidget(splitter)

        # Bottom panels
        self.token_panel = TokenUsagePanel()
        self.debug_console = DebugConsole()
        layout.addWidget(self.token_panel)
        layout.addWidget(self.debug_console)

        # Connect signal
        self.prompt_editor.prompt_run.connect(self.handle_prompt_run)

        # Apply theme
        self.apply_theme()

    def handle_prompt_run(self, prompt: str):
        # Clear old traces
        self.trace_view.clear_traces()

        # Top-level trace item
        top = QTreeWidgetItem(["handle_prompt_run", prompt, "Started"])
        self.trace_view.tree.addTopLevelItem(top)

        # Sub-operations
        self.output_view.clear_output()
        self.trace_view.add_child_trace(top, "clear_output", [], "Cleared")

        self.output_view.stream_output(f"[Streaming]: {prompt}", delay=20)
        self.trace_view.add_child_trace(top, "stream_output", [prompt], "Streaming")

        self.token_panel.update(prompt, model="william-3.5")
        self.trace_view.add_child_trace(top, "update_token_panel", ["william-3.5"], "Updated")

        self.debug_console.write_log(f"Prompt submitted: {prompt}", level="INFO")
        self.debug_console.write_log("Streaming started...", level="DEBUG")
        self.debug_console.write_log("API call failed", level="ERROR")
        self.trace_view.add_child_trace(top, "write_log", ["INFO", "DEBUG", "ERROR"], "Logged")

        self.trace_view.expand_trace(top)

    def closeEvent(self, event):
        self.prompt_editor.save_tabs_to_session()
        event.accept()

    def toggle_theme(self):
        if self.current_theme == "dark":
            self.current_theme = "light"
            self.theme_toggle_btn.setText("Switch to Dark Theme")
        else:
            self.current_theme = "dark"
            self.theme_toggle_btn.setText("Switch to Light Theme")
        self.apply_theme()

    def apply_theme(self):
        from PyQt5.QtWidgets import QApplication
        if self.current_theme == "dark":
            QApplication.instance().setStyleSheet(styles.get_dark_theme())
        else:
            QApplication.instance().setStyleSheet(styles.get_light_theme())
    def animate_snake_title(self):
    # Snake body made of head and trail symbols
        snake_head = "🐍"
        snake_body = ["🟩", "🟨", "⬛"]  # Colorful body parts
        snake_length = 50  # Total visible length

        base = self.snake_title_base
        padding = " " * 10
        full_space = list(padding + base + padding)
        pos = self.snake_index % len(full_space)

    # Insert snake head
        full_space[pos] = snake_head

    # Add trail
        for i in range(1, snake_length):
            trail_pos = pos - i
            if 0 <= trail_pos < len(full_space):
                full_space[trail_pos] = snake_body[i % len(snake_body)]

    # Join and update
        animated = "".join(full_space)
        self.setWindowTitle(animated.strip())

        self.snake_index += 1

