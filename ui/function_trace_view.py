from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTreeWidget, QTreeWidgetItem

class FunctionTraceView(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Function", "Arguments", "Result"])
        self.tree.setColumnWidth(0, 200)
        self.tree.setColumnWidth(1, 300)
        layout.addWidget(self.tree)

    def add_trace(self, func_name: str, args: list, result: str):
        """
        Add a function call as a top-level item.
        """
        args_str = ", ".join(map(str, args)) if isinstance(args, (list, tuple)) else str(args)
        item = QTreeWidgetItem([func_name, args_str, str(result)])
        self.tree.addTopLevelItem(item)
        self.tree.expandItem(item)  # ensure it's visible

    def add_child_trace(self, parent_item: QTreeWidgetItem, func_name: str, args: list, result: str):
        """
        Add a nested child trace under a given parent item.
        """
        args_str = ", ".join(map(str, args)) if isinstance(args, (list, tuple)) else str(args)
        child_item = QTreeWidgetItem([func_name, args_str, str(result)])
        parent_item.addChild(child_item)
        self.tree.expandItem(parent_item)
        
    def expand_trace(self, item: QTreeWidgetItem):
        self.tree.expandItem(item)    

    def clear_traces(self):
        """Clear all function traces."""
        self.tree.clear()
