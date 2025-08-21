"""
Text Input Widget
Widget for raw CV text input and file import
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, 
                               QPushButton, QLabel, QFileDialog, QMessageBox,
                               QFrame)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QDragEnterEvent, QDropEvent

from utils.file_handler import FileHandler

logger = logging.getLogger(__name__)

class TextInputWidget(QWidget):
    """Widget for raw CV text input"""
    
    # Signals
    text_changed = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.file_handler = FileHandler()
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Header section
        self.create_header_section(layout)
        
        # Instructions
        self.create_instructions_section(layout)
        
        # Text editor
        self.create_text_editor_section(layout)
        
        # Footer with stats
        self.create_footer_section(layout)
        
        # Apply styles
        self.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
            QPushButton:disabled {
                background-color: #6c757d;
            }
            QTextEdit {
                border: 2px solid #dee2e6;
                border-radius: 6px;
                padding: 10px;
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 11px;
                line-height: 1.4;
            }
            QTextEdit:focus {
                border-color: #007bff;
            }
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #e9ecef;
                border-radius: 4px;
                padding: 10px;
            }
        """)
    
    def create_header_section(self, layout):
        """Create header with title and import button"""
        header_layout = QHBoxLayout()
        
        # Title
        title_label = QLabel("Raw CV Text Input")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50;")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        # Import button
        self.import_btn = QPushButton("📁 Import File")
        self.import_btn.clicked.connect(self.import_file)
        self.import_btn.setToolTip("Import CV from DOCX or text file")
        header_layout.addWidget(self.import_btn)
        
        layout.addLayout(header_layout)
    
    def create_instructions_section(self, layout):
        """Create instructions frame"""
        instructions_frame = QFrame()
        instructions_layout = QVBoxLayout(instructions_frame)
        instructions_layout.setContentsMargins(15, 10, 15, 10)
        
        instructions_title = QLabel("How to use:")
        instructions_title.setStyleSheet("font-weight: bold; color: #495057;")
        instructions_layout.addWidget(instructions_title)
        
        instructions_text = QLabel(
            "1. Paste your CV content below or import from a file\n"
            "2. The text can be unstructured - our AI will organize it\n"
            "3. Click 'AI Process Text' in the navigation panel to extract CV information\n"
            "4. Review and edit the results in the manual editor sections"
        )
        instructions_text.setStyleSheet("color: #6c757d; font-size: 11px; line-height: 1.5;")
        instructions_text.setWordWrap(True)
        instructions_layout.addWidget(instructions_text)
        
        layout.addWidget(instructions_frame)
    
    def create_text_editor_section(self, layout):
        """Create main text editor"""
        # Text editor
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText(
            "Paste or type your CV content here...\n\n"
            "Example:\n"
            "John Smith\n"
            "Software Engineer\n"
            "john.smith@email.com | +1-555-0123\n"
            "LinkedIn: linkedin.com/in/johnsmith\n\n"
            "PROFESSIONAL SUMMARY\n"
            "Experienced software engineer with 5+ years in full-stack development...\n\n"
            "WORK EXPERIENCE\n"
            "Senior Software Engineer\n"
            "TechCorp Inc. | San Francisco, CA | 2020 - Present\n"
            "• Led development of microservices architecture\n"
            "• Improved system performance by 40%\n\n"
            "EDUCATION\n"
            "Bachelor of Science in Computer Science\n"
            "University of California, Berkeley | 2015-2019\n\n"
            "SKILLS\n"
            "Python, JavaScript, React, Node.js, AWS, Docker, Kubernetes"
        )
        
        # Enable drag and drop
        self.text_edit.setAcceptDrops(True)
        self.text_edit.dragEnterEvent = self.drag_enter_event
        self.text_edit.dropEvent = self.drop_event
        
        # Connect text change signal
        self.text_edit.textChanged.connect(self.on_text_changed)
        
        layout.addWidget(self.text_edit)
    
    def create_footer_section(self, layout):
        """Create footer with statistics"""
        footer_layout = QHBoxLayout()
        
        # Statistics label
        self.stats_label = QLabel("0 characters, 0 words, 0 lines")
        self.stats_label.setStyleSheet("color: #6c757d; font-size: 10px;")
        footer_layout.addWidget(self.stats_label)
        
        footer_layout.addStretch()
        
        # Clear button
        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear_text)
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                padding: 6px 12px;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        footer_layout.addWidget(self.clear_btn)
        
        layout.addLayout(footer_layout)
    
    def drag_enter_event(self, event: QDragEnterEvent):
        """Handle drag enter event"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1:
                file_path = urls[0].toLocalFile()
                if self.file_handler.is_supported_format(file_path):
                    event.acceptProposedAction()
                    return
        
        if event.mimeData().hasText():
            event.acceptProposedAction()
    
    def drop_event(self, event: QDropEvent):
        """Handle drop event"""
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if len(urls) == 1:
                file_path = urls[0].toLocalFile()
                self.load_file_content(file_path)
        elif event.mimeData().hasText():
            text = event.mimeData().text()
            cursor = self.text_edit.textCursor()
            cursor.insertText(text)
    
    def import_file(self):
        """Import file dialog"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Import CV File",
            "",
            "All Supported Files (*.txt *.docx);;Text Files (*.txt);;Word Documents (*.docx);;All Files (*)"
        )
        
        if file_path:
            self.load_file_content(file_path)
    
    def load_file_content(self, file_path: str):
        """Load content from file"""
        try:
            content = self.file_handler.read_file(file_path)
            self.text_edit.setPlainText(content)
            
            # Show success message
            file_name = file_path.split('/')[-1] if '/' in file_path else file_path.split('\\')[-1]
            QMessageBox.information(
                self,
                "Import Successful",
                f"Successfully imported content from '{file_name}'"
            )
            
        except Exception as e:
            logger.error(f"Failed to import file: {e}")
            QMessageBox.critical(
                self,
                "Import Error",
                f"Failed to import file:\n{str(e)}"
            )
    
    def on_text_changed(self):
        """Handle text content changes"""
        text = self.text_edit.toPlainText()
        
        # Update statistics
        char_count = len(text)
        word_count = len(text.split()) if text.strip() else 0
        line_count = len(text.splitlines()) if text else 0
        
        self.stats_label.setText(f"{char_count} characters, {word_count} words, {line_count} lines")
        
        # Emit text change signal
        self.text_changed.emit(text)
    
    def get_text(self) -> str:
        """Get current text content"""
        return self.text_edit.toPlainText()
    
    def set_text(self, text: str):
        """Set text content"""
        self.text_edit.setPlainText(text)
    
    def clear_text(self):
        """Clear text content"""
        self.text_edit.clear()
    
    def append_text(self, text: str):
        """Append text to current content"""
        self.text_edit.append(text)
