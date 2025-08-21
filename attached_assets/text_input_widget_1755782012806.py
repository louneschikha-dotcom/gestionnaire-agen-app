"""
Text input widget for CV content
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QTextEdit, QPushButton, 
                              QLabel, QHBoxLayout, QFileDialog, QMessageBox)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QFont, QDragEnterEvent, QDropEvent

from utils.file_handler import FileHandler

logger = logging.getLogger(__name__)

class TextInputWidget(QWidget):
    """Widget for text input and file import"""
    
    text_changed = Signal(str)
    process_requested = Signal()
    
    def __init__(self):
        super().__init__()
        self.file_handler = FileHandler()
        self.init_ui()
        
    def init_ui(self):
        """Initialize user interface"""
        layout = QVBoxLayout(self)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("CV Text Input")
        title_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2c3e50;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Import button
        import_btn = QPushButton("Import File")
        import_btn.clicked.connect(self.import_file)
        header_layout.addWidget(import_btn)
        
        # Process button
        self.process_btn = QPushButton("Process CV")
        self.process_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                padding: 8px 16px;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.process_btn.clicked.connect(self.process_requested.emit)
        header_layout.addWidget(self.process_btn)
        
        layout.addLayout(header_layout)
        
        # Instructions
        instructions = QLabel(
            "Paste your CV text below or import a file. The AI will automatically organize it into professional sections."
        )
        instructions.setStyleSheet("color: #7f8c8d; font-style: italic; margin-bottom: 10px;")
        instructions.setWordWrap(True)
        layout.addWidget(instructions)
        
        # Text editor
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText(
            "Paste your CV content here...\n\n"
            "Example:\n"
            "John Doe\n"
            "Software Engineer\n"
            "john.doe@email.com | +1-555-123-4567\n"
            "LinkedIn: linkedin.com/in/johndoe\n\n"
            "EXPERIENCE:\n"
            "Senior Developer at TechCorp (2020-2023)\n"
            "- Developed web applications using Python and React\n"
            "- Led team of 5 developers\n\n"
            "EDUCATION:\n"
            "Master of Science in Computer Science\n"
            "University of Technology (2018-2020)\n\n"
            "SKILLS:\n"
            "Python, JavaScript, React, SQL, Git, Agile"
        )
        
        # Set font
        font = QFont("Consolas", 10)
        if not font.exactMatch():
            font = QFont("Courier", 10)
        self.text_edit.setFont(font)
        
        # Enable drag and drop
        self.text_edit.setAcceptDrops(True)
        self.text_edit.dragEnterEvent = self.drag_enter_event
        self.text_edit.dropEvent = self.drop_event
        
        # Connect text change signal
        self.text_edit.textChanged.connect(self.on_text_changed)
        
        layout.addWidget(self.text_edit)
        
        # Stats label
        self.stats_label = QLabel("0 characters, 0 words")
        self.stats_label.setStyleSheet("color: #95a5a6; font-size: 11px;")
        layout.addWidget(self.stats_label)
    
    def drag_enter_event(self, event: QDragEnterEvent):
        """Handle drag enter event"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1:
                file_path = urls[0].toLocalFile()
                if file_path.lower().endswith(('.txt', '.docx')):
                    event.acceptProposedAction()
        elif event.mimeData().hasText():
            event.acceptProposedAction()
    
    def drop_event(self, event: QDropEvent):
        """Handle drop event"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1:
                file_path = urls[0].toLocalFile()
                try:
                    content = self.file_handler.read_file(file_path)
                    self.text_edit.setPlainText(content)
                except Exception as e:
                    QMessageBox.critical(self, "File Error", f"Failed to read file:\n{str(e)}")
        elif event.mimeData().hasText():
            text = event.mimeData().text()
            self.text_edit.insertPlainText(text)
    
    def on_text_changed(self):
        """Handle text content changes"""
        text = self.text_edit.toPlainText()
        
        # Update statistics
        char_count = len(text)
        word_count = len(text.split()) if text.strip() else 0
        self.stats_label.setText(f"{char_count} characters, {word_count} words")
        
        # Enable/disable process button
        self.process_btn.setEnabled(word_count > 10)
        
        # Emit text change signal
        self.text_changed.emit(text)
    
    def import_file(self):
        """Import file dialog"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Import CV Text File",
            "",
            "Text Files (*.txt);;Word Documents (*.docx);;All Files (*)"
        )
        
        if file_path:
            try:
                content = self.file_handler.read_file(file_path)
                self.text_edit.setPlainText(content)
            except Exception as e:
                QMessageBox.critical(self, "Import Error", f"Failed to import file:\n{str(e)}")
    
    def get_text(self):
        """Get current text content"""
        return self.text_edit.toPlainText()
    
    def set_text(self, text):
        """Set text content"""
        self.text_edit.setPlainText(text)
    
    def clear(self):
        """Clear text content"""
        self.text_edit.clear()
