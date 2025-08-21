"""
Main window for CVGeniusAI application
"""

import logging
from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                              QSplitter, QStatusBar, QMenuBar, QMenu, QMessageBox,
                              QFileDialog, QProgressBar, QTabWidget)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QAction

from ui.widgets.text_input_widget import TextInputWidget
from ui.widgets.preview_widget import PreviewWidget
from ui.widgets.config_panel import ConfigPanel
from core.cv_analyzer import CVAnalyzer
from core.export_manager import ExportManager
from models.cv_data import CVData
from utils.file_handler import FileHandler

logger = logging.getLogger(__name__)

class ProcessingThread(QThread):
    """Thread for processing CV text analysis"""
    finished = Signal(dict)
    error = Signal(str)
    
    def __init__(self, text, language="en"):
        super().__init__()
        self.text = text
        self.language = language
        self.analyzer = CVAnalyzer()
    
    def run(self):
        try:
            result = self.analyzer.analyze_text(self.text, self.language)
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(str(e))

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.cv_data = CVData()
        self.export_manager = ExportManager()
        self.file_handler = FileHandler()
        self.processing_thread = None
        
        self.init_ui()
        self.setup_connections()
        
    def init_ui(self):
        """Initialize user interface"""
        self.setWindowTitle("CVGeniusAI - Professional CV Generator")
        self.setGeometry(100, 100, 1400, 900)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create main layout
        main_layout = QHBoxLayout(central_widget)
        
        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Orientation.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel - Text input and configuration
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        # Text input widget
        self.text_input = TextInputWidget()
        left_layout.addWidget(self.text_input, 3)  # 75% of space
        
        # Configuration panel
        self.config_panel = ConfigPanel()
        left_layout.addWidget(self.config_panel, 1)  # 25% of space
        
        # Right panel - Tabs for Preview and Editor
        from ui.widgets.cv_editor_widget import CVEditorWidget
        
        right_tabs = QTabWidget()
        
        # Preview tab
        self.preview_widget = PreviewWidget()
        right_tabs.addTab(self.preview_widget, "Preview")
        
        # Editor tab
        self.editor_widget = CVEditorWidget()
        right_tabs.addTab(self.editor_widget, "Manual Edit")
        
        # Add panels to splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(right_tabs)
        splitter.setStretchFactor(0, 1)  # Left panel
        splitter.setStretchFactor(1, 1)  # Right tabs
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        # Progress bar for processing
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)
        
        self.status_bar.showMessage("Ready - Paste or import CV text to begin")
    
    def create_menu_bar(self):
        """Create application menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        # Import action
        import_action = QAction("&Import Text File...", self)
        import_action.setShortcut("Ctrl+O")
        import_action.triggered.connect(self.import_file)
        file_menu.addAction(import_action)
        
        file_menu.addSeparator()
        
        # Export actions
        export_pdf_action = QAction("Export as &PDF...", self)
        export_pdf_action.setShortcut("Ctrl+P")
        export_pdf_action.triggered.connect(self.export_pdf)
        file_menu.addAction(export_pdf_action)
        
        export_docx_action = QAction("Export as &Word...", self)
        export_docx_action.triggered.connect(self.export_docx)
        file_menu.addAction(export_docx_action)
        
        file_menu.addSeparator()
        
        # Exit action
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("&Tools")
        
        # Process action
        process_action = QAction("&Process CV", self)
        process_action.setShortcut("F5")
        process_action.triggered.connect(self.process_cv_text)
        tools_menu.addAction(process_action)
        
        # Clear action
        clear_action = QAction("&Clear All", self)
        clear_action.setShortcut("Ctrl+N")
        clear_action.triggered.connect(self.clear_all)
        tools_menu.addAction(clear_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        # About action
        about_action = QAction("&About CVGeniusAI", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_connections(self):
        """Setup signal-slot connections"""
        # Text input signals
        self.text_input.text_changed.connect(self.on_text_changed)
        self.text_input.process_requested.connect(self.process_cv_text)
        
        # Configuration panel signals
        self.config_panel.template_changed.connect(self.on_template_changed)
        self.config_panel.settings_changed.connect(self.on_settings_changed)
        self.config_panel.photo_uploaded.connect(self.on_photo_uploaded)
        
        # Editor connections
        self.editor_widget.cv_updated.connect(self.on_cv_manually_updated)
    
    def on_text_changed(self, text):
        """Handle text input changes"""
        if len(text.strip()) > 50:  # Auto-process for substantial content
            self.process_cv_text()
    
    def on_template_changed(self, template_name):
        """Handle template change"""
        self.preview_widget.set_template(template_name)
        self.update_preview()
    
    def on_settings_changed(self, settings):
        """Handle configuration settings change"""
        self.preview_widget.update_settings(settings)
        self.update_preview()
    
    def on_photo_uploaded(self, photo_path):
        """Handle profile photo upload"""
        self.cv_data.photo_path = photo_path
        self.update_preview()
    
    def on_cv_manually_updated(self, cv_data):
        """Handle manual CV updates from editor"""
        self.cv_data = cv_data
        self.update_preview()
        # Also load updated data into editor
        self.editor_widget.load_cv_data(self.cv_data)
    
    def import_file(self):
        """Import text file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Import CV Text File",
            "",
            "Text Files (*.txt);;Word Documents (*.docx);;All Files (*)"
        )
        
        if file_path:
            try:
                content = self.file_handler.read_file(file_path)
                self.text_input.set_text(content)
                self.status_bar.showMessage(f"Imported: {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Import Error", f"Failed to import file:\n{str(e)}")
    
    def process_cv_text(self):
        """Process CV text using AI analysis"""
        text = self.text_input.get_text()
        if not text.strip():
            QMessageBox.warning(self, "No Text", "Please enter or import CV text first.")
            return
        
        # Show progress
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.status_bar.showMessage("Processing CV text...")
        
        # Start processing in background thread
        language = self.config_panel.get_language()
        self.processing_thread = ProcessingThread(text, language)
        self.processing_thread.finished.connect(self.on_processing_finished)
        self.processing_thread.error.connect(self.on_processing_error)
        self.processing_thread.start()
    
    def on_processing_finished(self, result):
        """Handle processing completion"""
        self.progress_bar.setVisible(False)
        self.status_bar.showMessage("CV processed successfully")
        
        # Update CV data
        self.cv_data.update_from_analysis(result)
        
        # Update preview
        self.update_preview()
        
        # Load data into editor for manual editing
        if self.cv_data.has_content():
            self.editor_widget.load_cv_data(self.cv_data)
        
        # Show summary
        sections_found = len([k for k, v in result.items() if v])
        self.status_bar.showMessage(f"CV processed - {sections_found} sections identified")
    
    def on_processing_error(self, error_message):
        """Handle processing error"""
        self.progress_bar.setVisible(False)
        self.status_bar.showMessage("Processing failed")
        QMessageBox.critical(self, "Processing Error", f"Failed to process CV:\n{error_message}")
    
    def update_preview(self):
        """Update CV preview"""
        template_name = self.config_panel.get_template()
        settings = self.config_panel.get_settings()
        self.preview_widget.update_cv(self.cv_data, template_name, settings)
    
    def export_pdf(self):
        """Export CV as PDF"""
        if not self.cv_data.has_content():
            QMessageBox.warning(self, "No Content", "Please process CV text first.")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export CV as PDF",
            "cv_export.pdf",
            "PDF Files (*.pdf)"
        )
        
        if file_path:
            try:
                template_name = self.config_panel.get_template()
                settings = self.config_panel.get_settings()
                self.export_manager.export_pdf(self.cv_data, file_path, template_name, settings)
                self.status_bar.showMessage(f"PDF exported: {file_path}")
                QMessageBox.information(self, "Export Complete", f"CV exported successfully:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Export Error", f"Failed to export PDF:\n{str(e)}")
    
    def export_docx(self):
        """Export CV as Word document"""
        if not self.cv_data.has_content():
            QMessageBox.warning(self, "No Content", "Please process CV text first.")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export CV as Word Document",
            "cv_export.docx",
            "Word Documents (*.docx)"
        )
        
        if file_path:
            try:
                template_name = self.config_panel.get_template()
                settings = self.config_panel.get_settings()
                self.export_manager.export_docx(self.cv_data, file_path, template_name, settings)
                self.status_bar.showMessage(f"DOCX exported: {file_path}")
                QMessageBox.information(self, "Export Complete", f"CV exported successfully:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Export Error", f"Failed to export DOCX:\n{str(e)}")
    
    def clear_all(self):
        """Clear all content"""
        reply = QMessageBox.question(
            self, 
            "Clear All", 
            "Are you sure you want to clear all content?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.text_input.clear()
            self.cv_data.clear()
            self.preview_widget.clear()
            self.status_bar.showMessage("All content cleared")
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self,
            "About CVGeniusAI",
            """<h3>CVGeniusAI v1.0.0</h3>
            <p>Professional CV Generator with AI-powered text analysis</p>
            <p>Transform unstructured text into professional resumes</p>
            <p><b>Features:</b></p>
            <ul>
            <li>Offline AI processing</li>
            <li>Multiple professional templates</li>
            <li>PDF and Word export</li>
            <li>Multi-language support</li>
            </ul>
            <p>Built with Python and PySide6</p>"""
        )
