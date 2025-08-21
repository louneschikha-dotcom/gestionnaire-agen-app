"""
Editor Panel Widget
Central panel containing different editing modes and forms
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QStackedWidget, 
                               QMessageBox, QFileDialog)
from PySide6.QtCore import Qt, Signal

from ui.widgets.text_input_widget import TextInputWidget
from ui.widgets.manual_editor_widget import ManualEditorWidget
from models.cv_data import CVData
from utils.file_handler import FileHandler

logger = logging.getLogger(__name__)

class EditorPanel(QWidget):
    """Central editor panel containing all editing widgets"""
    
    # Signals
    cv_data_changed = Signal(object)
    section_focus_requested = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.current_cv_data = None
        self.file_handler = FileHandler()
        self.setup_ui()
        self.connect_signals()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Create stacked widget for different editor modes
        self.stacked_widget = QStackedWidget()
        
        # Create editor widgets
        self.text_input_widget = TextInputWidget()
        self.manual_editor_widget = ManualEditorWidget()
        
        # Add widgets to stack
        self.stacked_widget.addWidget(self.text_input_widget)
        self.stacked_widget.addWidget(self.manual_editor_widget)
        
        layout.addWidget(self.stacked_widget)
        
        # Set default view
        self.set_active_section("text_input")
    
    def connect_signals(self):
        """Connect widget signals"""
        # Text input widget signals
        self.text_input_widget.text_changed.connect(self.on_text_changed)
        
        # Manual editor widget signals
        self.manual_editor_widget.cv_data_changed.connect(self.on_cv_data_changed)
        self.manual_editor_widget.section_focus_requested.connect(self.section_focus_requested.emit)
    
    def set_active_section(self, section_name: str):
        """Set active editing section"""
        section_widgets = {
            "text_input": self.text_input_widget,
            "contact": self.manual_editor_widget,
            "summary": self.manual_editor_widget,
            "experience": self.manual_editor_widget,
            "education": self.manual_editor_widget,
            "skills": self.manual_editor_widget,
            "projects": self.manual_editor_widget
        }
        
        widget = section_widgets.get(section_name)
        if widget:
            self.stacked_widget.setCurrentWidget(widget)
            
            # If it's the manual editor, set the active section
            if widget == self.manual_editor_widget:
                self.manual_editor_widget.set_active_section(section_name)
    
    def set_cv_data(self, cv_data: CVData):
        """Set CV data for editing"""
        self.current_cv_data = cv_data
        
        # Update manual editor
        self.manual_editor_widget.set_cv_data(cv_data)
        
        # Clear text input if CV has structured data
        if cv_data and cv_data.has_content():
            self.text_input_widget.clear_text()
    
    def get_cv_data(self) -> CVData:
        """Get current CV data"""
        return self.current_cv_data
    
    def get_raw_text(self) -> str:
        """Get raw text from text input widget"""
        return self.text_input_widget.get_text()
    
    def on_text_changed(self, text: str):
        """Handle raw text changes"""
        # Text changes don't directly affect CV data
        # They need to be processed through AI first
        pass
    
    def on_cv_data_changed(self, cv_data: CVData):
        """Handle structured CV data changes"""
        self.current_cv_data = cv_data
        self.cv_data_changed.emit(cv_data)
    
    def import_file(self):
        """Import CV from file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Import CV File",
            "",
            "All Supported Files (*.txt *.docx);;Text Files (*.txt);;Word Documents (*.docx);;All Files (*)"
        )
        
        if file_path:
            try:
                content = self.file_handler.read_file(file_path)
                self.text_input_widget.set_text(content)
                
                # Switch to text input view
                self.set_active_section("text_input")
                
                QMessageBox.information(
                    self, 
                    "Import Successful", 
                    f"File imported successfully!\n\nUse 'AI Process Text' to extract CV information from the imported content."
                )
                
            except Exception as e:
                logger.error(f"Failed to import file: {e}")
                QMessageBox.critical(
                    self,
                    "Import Error",
                    f"Failed to import file:\n{str(e)}"
                )
    
    def clear_all(self):
        """Clear all editor content"""
        self.text_input_widget.clear_text()
        self.manual_editor_widget.clear_all()
        self.current_cv_data = None
