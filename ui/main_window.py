"""
Main Window UI
Central window containing all main application panels
"""

import logging
from PySide6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QSplitter, 
                               QMessageBox, QProgressDialog)
from PySide6.QtCore import Qt, Signal, QThread, QTimer
from PySide6.QtGui import QFont

from ui.widgets.navigation_panel import NavigationPanel
from ui.widgets.editor_panel import EditorPanel
from ui.widgets.preview_panel import PreviewPanel
from models.cv_data import CVData
from core.ai_processor import AIProcessor

logger = logging.getLogger(__name__)

class MainWindow(QWidget):
    """Main application window"""
    
    # Signals
    cv_data_changed = Signal(object)
    status_message = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.current_cv_data = None
        self.ai_processor = AIProcessor()
        
        # Undo/Redo stacks
        self.undo_stack = []
        self.redo_stack = []
        self.max_undo_steps = 50
        
        self.setup_ui()
        self.connect_signals()
        
        # Auto-save timer for undo states
        self.undo_timer = QTimer()
        self.undo_timer.timeout.connect(self.save_undo_state)
        self.undo_timer.setSingleShot(True)
        
        logger.info("Main window initialized")
    
    def setup_ui(self):
        """Setup the user interface"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Create main splitter
        self.main_splitter = QSplitter(Qt.Horizontal)
        
        # Create panels
        self.navigation_panel = NavigationPanel()
        self.editor_panel = EditorPanel()
        self.preview_panel = PreviewPanel()
        
        # Set panel sizes
        self.navigation_panel.setMinimumWidth(250)
        self.navigation_panel.setMaximumWidth(400)
        
        self.editor_panel.setMinimumWidth(400)
        
        self.preview_panel.setMinimumWidth(350)
        
        # Add panels to splitter
        self.main_splitter.addWidget(self.navigation_panel)
        self.main_splitter.addWidget(self.editor_panel)
        self.main_splitter.addWidget(self.preview_panel)
        
        # Set initial splitter sizes
        self.main_splitter.setSizes([300, 600, 500])
        
        # Configure splitter
        self.main_splitter.setChildrenCollapsible(False)
        self.main_splitter.setHandleWidth(1)
        
        layout.addWidget(self.main_splitter)
    
    def connect_signals(self):
        """Connect UI signals"""
        # Navigation panel signals
        self.navigation_panel.section_changed.connect(self.on_section_changed)
        self.navigation_panel.template_changed.connect(self.on_template_changed)
        self.navigation_panel.ai_process_requested.connect(self.process_with_ai)
        self.navigation_panel.import_requested.connect(self.import_cv_file)
        self.navigation_panel.export_requested.connect(self.export_cv_file)
        
        # Editor panel signals
        self.editor_panel.cv_data_changed.connect(self.on_cv_data_changed)
        self.editor_panel.section_focus_requested.connect(self.navigation_panel.set_active_section)
        
        # Preview panel signals
        self.preview_panel.template_changed.connect(self.on_template_changed)
    
    def set_cv_data(self, cv_data: CVData):
        """Set the current CV data"""
        self.current_cv_data = cv_data
        
        # Update all panels
        self.editor_panel.set_cv_data(cv_data)
        self.preview_panel.set_cv_data(cv_data)
        self.navigation_panel.set_cv_data(cv_data)
        
        # Clear undo/redo stacks
        self.undo_stack.clear()
        self.redo_stack.clear()
        
        self.status_message.emit("CV data loaded")
        logger.info("CV data set in main window")
    
    def get_cv_data(self) -> CVData:
        """Get current CV data"""
        return self.current_cv_data
    
    def on_section_changed(self, section_name: str):
        """Handle section change in navigation"""
        self.editor_panel.set_active_section(section_name)
        self.status_message.emit(f"Switched to {section_name} section")
    
    def on_template_changed(self, template_name: str):
        """Handle template change"""
        if self.current_cv_data:
            self.save_undo_state()
            self.current_cv_data.template_name = template_name
            self.current_cv_data.update_modification_time()
            
            # Update preview
            self.preview_panel.set_template(template_name)
            
            # Emit change signal
            self.cv_data_changed.emit(self.current_cv_data)
            
            self.status_message.emit(f"Template changed to {template_name}")
    
    def on_cv_data_changed(self, cv_data: CVData):
        """Handle CV data changes from editor"""
        self.current_cv_data = cv_data
        
        # Update preview
        self.preview_panel.set_cv_data(cv_data)
        
        # Update navigation
        self.navigation_panel.update_cv_summary(cv_data)
        
        # Start undo timer
        self.undo_timer.start(1000)  # Save undo state after 1 second of inactivity
        
        # Emit change signal
        self.cv_data_changed.emit(cv_data)
    
    def save_undo_state(self):
        """Save current state for undo"""
        if self.current_cv_data:
            # Clear redo stack when new state is saved
            self.redo_stack.clear()
            
            # Add current state to undo stack
            self.undo_stack.append(self.current_cv_data.clone())
            
            # Limit undo stack size
            if len(self.undo_stack) > self.max_undo_steps:
                self.undo_stack.pop(0)
    
    def undo_last_change(self):
        """Undo last change"""
        if self.undo_stack:
            # Save current state to redo stack
            if self.current_cv_data:
                self.redo_stack.append(self.current_cv_data.clone())
            
            # Restore previous state
            previous_state = self.undo_stack.pop()
            self.set_cv_data(previous_state)
            
            self.status_message.emit("Undid last change")
        else:
            self.status_message.emit("Nothing to undo")
    
    def redo_last_change(self):
        """Redo last change"""
        if self.redo_stack:
            # Save current state to undo stack
            if self.current_cv_data:
                self.undo_stack.append(self.current_cv_data.clone())
            
            # Restore next state
            next_state = self.redo_stack.pop()
            self.set_cv_data(next_state)
            
            self.status_message.emit("Redid last change")
        else:
            self.status_message.emit("Nothing to redo")
    
    def process_with_ai(self):
        """Process current text input with AI"""
        raw_text = self.editor_panel.get_raw_text()
        if not raw_text or not raw_text.strip():
            QMessageBox.warning(self, "Warning", "Please enter some CV text to process.")
            return
        
        # Show progress dialog
        progress = QProgressDialog("Processing CV with AI...", "Cancel", 0, 0, self)
        progress.setWindowModality(Qt.WindowModal)
        progress.setMinimumDuration(0)
        progress.show()
        
        # Process in separate thread
        self.ai_thread = AIProcessingThread(self.ai_processor, raw_text)
        self.ai_thread.processing_finished.connect(self.on_ai_processing_finished)
        self.ai_thread.processing_error.connect(self.on_ai_processing_error)
        self.ai_thread.finished.connect(progress.close)
        self.ai_thread.start()
    
    def on_ai_processing_finished(self, cv_data: CVData):
        """Handle AI processing completion"""
        self.save_undo_state()
        self.set_cv_data(cv_data)
        self.status_message.emit("AI processing completed successfully")
        
        # Switch to contact section to show results
        self.navigation_panel.set_active_section("contact")
    
    def on_ai_processing_error(self, error_message: str):
        """Handle AI processing error"""
        QMessageBox.critical(self, "AI Processing Error", f"Failed to process CV:\n{error_message}")
        self.status_message.emit("AI processing failed")
    
    def import_cv_file(self):
        """Import CV from file"""
        self.editor_panel.import_file()
    
    def export_cv_file(self):
        """Export CV to file"""
        if not self.current_cv_data or not self.current_cv_data.has_content():
            QMessageBox.warning(self, "Warning", "No CV content to export.")
            return
        
        from ui.dialogs.export_dialog import ExportDialog
        dialog = ExportDialog(self, self.current_cv_data)
        dialog.exec()
    
    def toggle_preview_panel(self):
        """Toggle preview panel visibility"""
        if self.preview_panel.isVisible():
            self.preview_panel.hide()
        else:
            self.preview_panel.show()
    
    def zoom_in_preview(self):
        """Zoom in preview"""
        self.preview_panel.zoom_in()
    
    def zoom_out_preview(self):
        """Zoom out preview"""
        self.preview_panel.zoom_out()
    
    def get_raw_text(self) -> str:
        """Get raw text from editor"""
        return self.editor_panel.get_raw_text()

class AIProcessingThread(QThread):
    """Thread for AI processing to avoid blocking UI"""
    
    processing_finished = Signal(object)
    processing_error = Signal(str)
    
    def __init__(self, ai_processor, raw_text):
        super().__init__()
        self.ai_processor = ai_processor
        self.raw_text = raw_text
    
    def run(self):
        """Run AI processing in background"""
        try:
            cv_data = self.ai_processor.process_text(self.raw_text)
            self.processing_finished.emit(cv_data)
        except Exception as e:
            logger.error(f"AI processing error: {e}", exc_info=True)
            self.processing_error.emit(str(e))
