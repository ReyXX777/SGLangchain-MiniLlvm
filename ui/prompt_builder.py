from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTabWidget, QTextEdit, QPushButton,
    QHBoxLayout, QMenu, QAction, QMessageBox
)
from PyQt5.QtCore import pyqtSignal, Qt
from core.session_manager import save_prompt_tabs, load_prompt_tabs



class PromptBuilder(QWidget):
    prompt_run = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        # Tab + Buttons
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tabs.customContextMenuRequested.connect(self.open_context_menu)
        self.load_tabs_from_session()


        # Buttons
        button_layout = QHBoxLayout()
        self.run_button = QPushButton("Run Prompt")
        self.add_tab_button = QPushButton("New Tab")
        self.clear_button = QPushButton("Clear Tab")

        self.run_button.clicked.connect(self.run_prompt)
        self.add_tab_button.clicked.connect(self.add_tab)
        self.clear_button.clicked.connect(self.clear_current_tab)

        button_layout.addWidget(self.add_tab_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addStretch()
        button_layout.addWidget(self.run_button)

        # Layout assembly
        layout.addWidget(self.tabs)
        layout.addLayout(button_layout)

        # Init with one tab
        self.load_tabs_from_session()
        if self.tabs.count() == 0:
            self.add_tab()


    def add_tab(self):
        editor = QTextEdit()
        index = self.tabs.addTab(editor, f"Prompt {self.tabs.count() + 1}")
        self.tabs.setCurrentIndex(index)

    def close_tab(self, index):
        if self.tabs.count() > 1:
            self.tabs.removeTab(index)
        else:
            QMessageBox.warning(self, "Warning", "At least one tab must remain open.")

    def clear_current_tab(self):
        editor = self.tabs.currentWidget()
        if isinstance(editor, QTextEdit):
            editor.clear()

    def run_prompt(self):
        current_editor = self.tabs.currentWidget()
        if isinstance(current_editor, QTextEdit):
            prompt_text = current_editor.toPlainText().strip()
            if prompt_text:
                self.prompt_run.emit(prompt_text)

    def open_context_menu(self, position):
        index = self.tabs.tabBar().tabAt(position)
        if index == -1:
            return

        menu = QMenu()
        rename_action = QAction("Rename Tab")
        duplicate_action = QAction("Duplicate Tab")

        rename_action.triggered.connect(lambda: self.rename_tab(index))
        duplicate_action.triggered.connect(lambda: self.duplicate_tab(index))

        menu.addAction(rename_action)
        menu.addAction(duplicate_action)
        menu.exec_(self.tabs.mapToGlobal(position))

    def rename_tab(self, index):
        new_name, ok = QMessageBox.getText(self, "Rename Tab", "Enter new tab name:")
        if ok and new_name.strip():
            self.tabs.setTabText(index, new_name.strip())

    def duplicate_tab(self, index):
        editor = self.tabs.widget(index)
        if isinstance(editor, QTextEdit):
            new_editor = QTextEdit()
            new_editor.setText(editor.toPlainText())
            new_index = self.tabs.addTab(new_editor, f"{self.tabs.tabText(index)} (copy)")
            self.tabs.setCurrentIndex(new_index)
    
    def save_tabs_to_session(self):
        data = []
        for i in range(self.tabs.count()):
            editor = self.tabs.widget(i)
            title = self.tabs.tabText(i)
            if isinstance(editor, QTextEdit):
                content = editor.toPlainText()
                data.append({"title": title, "content": content})
        save_prompt_tabs(data)
    def load_tabs_from_session(self):
        tabs_data = load_prompt_tabs()
        if not tabs_data:
            self.add_tab()
            return

        self.tabs.clear()
        for item in tabs_data:
            editor = QTextEdit()
            editor.setText(item.get("content", ""))
            self.tabs.addTab(editor, item.get("title", "Prompt"))    
        
