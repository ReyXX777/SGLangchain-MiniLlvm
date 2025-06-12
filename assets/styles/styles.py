# assets/styles/styles.py

def get_dark_theme():
    return """
    QWidget { background-color: #2b2b2b; color: #dcdcdc; font-size: 14px; }
    QPushButton { background-color: #3c3f41; color: #ffffff; border: 1px solid #5a5a5a; padding: 6px 12px; }
    QPushButton:hover { background-color: #505357; }
    QTabBar::tab:selected { border-bottom: 2px solid #00acc1; }
    QTextEdit { background-color: #1e1e1e; color: #e0e0e0; }
    """

def get_light_theme():
    return """
    QWidget { background-color: #f0f0f0; color: #000000; font-size: 14px; }
    QPushButton { background-color: #e0e0e0; color: #000000; border: 1px solid #a0a0a0; padding: 6px 12px; }
    QPushButton:hover { background-color: #d0d0d0; }
    QTabBar::tab:selected { border-bottom: 2px solid #007acc; }
    QTextEdit { background-color: #ffffff; color: #000000; }
    """
