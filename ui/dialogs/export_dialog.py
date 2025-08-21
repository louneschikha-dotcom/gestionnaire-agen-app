"""
Export Dialog
Comprehensive export dialog with multiple format options and settings
"""

import logging
from pathlib import Path
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QComboBox, 
    QLineEdit, QPushButton, QLabel, QGroupBox, QCheckBox,
    QSpinBox, QFileDialog, QMessageBox, QProgressDialog,
    QTextEdit, QTabWidget, QWidget, QSlider, QButtonGroup,
    QRadioButton
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont

from models.cv_data import CVData
from exporters.pdf_exporter import PDFExporter
from exporters.docx_exporter import DOCXExporter
from exporters.latex_exporter import LaTeXExporter
from exporters.json_exporter import JSONExporter
from exporters.markdown_exporter import MarkdownExporter
from utils.config_manager import ConfigManager

logger = logging.getLogger(__name__)

class ExportWorkerThread(QThread):
    """Background thread for export operations"""
    
    export_finished = Signal(str)  # file_path
    export_error = Signal(str)  # error_message
    export_progress = Signal(int)  # progress percentage
    
    def __init__(self, exporter, cv_data, file_path, settings):
        super().__init__()
        self.exporter = exporter
        self.cv_data = cv_data
        self.file_path = file_path
        self.settings = settings
    
    def run(self):
        """Run export in background"""
        try:
            self.export_progress.emit(10)
            
            # Perform export
            result = self.exporter.export(self.cv_data, self.file_path, self.settings)
            
            self.export_progress.emit(90)
            
            if result:
                self.export_finished.emit(self.file_path)
            else:
                self.export_error.emit("Export operation returned False")
                
            self.export_progress.emit(100)
            
        except Exception as e:
            logger.error(f"Export error: {e}", exc_info=True)
            self.export_error.emit(str(e))

class ExportDialog(QDialog):
    """Comprehensive export dialog"""
    
    def __init__(self, parent=None, cv_data: CVData = None):
        super().__init__(parent)
        self.cv_data = cv_data
        self.config_manager = ConfigManager()
        self.export_thread = None
        
        self.setWindowTitle("Export CV")
        self.setModal(True)
        self.resize(600, 500)
        
        # Export format map
        self.exporters = {
            'pdf': PDFExporter(),
            'docx': DOCXExporter(),
            'latex': LaTeXExporter(),
            'json': JSONExporter(),
            'markdown': MarkdownExporter()
        }
        
        self.setup_ui()
        self.load_settings()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        
        # Tab widget for different export options
        self.tab_widget = QTabWidget()
        
        # Create tabs
        self.create_format_tab()
        self.create_pdf_settings_tab()
        self.create_docx_settings_tab()
        self.create_advanced_tab()
        
        layout.addWidget(self.tab_widget)
        
        # File selection
        file_group = QGroupBox("Export Location")
        file_layout = QFormLayout(file_group)
        
        file_selection_layout = QHBoxLayout()
        self.file_path_edit = QLineEdit()
        self.file_path_edit.setPlaceholderText("Choose export location...")
        file_selection_layout.addWidget(self.file_path_edit)
        
        browse_btn = QPushButton("Browse...")
        browse_btn.clicked.connect(self.browse_export_location)
        file_selection_layout.addWidget(browse_btn)
        
        file_layout.addRow("File:", file_selection_layout)
        
        layout.addWidget(file_group)
        
        # Button box
        button_layout = QHBoxLayout()
        
        # Preview button
        self.preview_btn = QPushButton("Preview")
        self.preview_btn.clicked.connect(self.preview_export)
        button_layout.addWidget(self.preview_btn)
        
        button_layout.addStretch()
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_btn)
        
        self.export_btn = QPushButton("Export")
        self.export_btn.setDefault(True)
        self.export_btn.clicked.connect(self.start_export)
        button_layout.addWidget(self.export_btn)
        
        layout.addLayout(button_layout)
        
        # Apply styles
        self.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #dee2e6;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-bottom: none;
                padding: 8px 16px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: white;
                border-bottom: 1px solid white;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
    
    def create_format_tab(self):
        """Create format selection tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Format selection
        format_group = QGroupBox("Export Format")
        format_layout = QVBoxLayout(format_group)
        
        self.format_group = QButtonGroup()
        
        # PDF option
        pdf_layout = QHBoxLayout()
        self.pdf_radio = QRadioButton("PDF")
        self.pdf_radio.setChecked(True)
        self.format_group.addButton(self.pdf_radio, 0)
        pdf_layout.addWidget(self.pdf_radio)
        
        pdf_desc = QLabel("High-quality PDF suitable for printing and sharing")
        pdf_desc.setStyleSheet("color: #6c757d; font-size: 11px; margin-left: 20px;")
        pdf_layout.addWidget(pdf_desc)
        pdf_layout.addStretch()
        
        format_layout.addLayout(pdf_layout)
        
        # DOCX option
        docx_layout = QHBoxLayout()
        self.docx_radio = QRadioButton("Microsoft Word (DOCX)")
        self.format_group.addButton(self.docx_radio, 1)
        docx_layout.addWidget(self.docx_radio)
        
        docx_desc = QLabel("Editable Word document for further customization")
        docx_desc.setStyleSheet("color: #6c757d; font-size: 11px; margin-left: 20px;")
        docx_layout.addWidget(docx_desc)
        docx_layout.addStretch()
        
        format_layout.addLayout(docx_layout)
        
        # LaTeX option
        latex_layout = QHBoxLayout()
        self.latex_radio = QRadioButton("LaTeX")
        self.format_group.addButton(self.latex_radio, 2)
        latex_layout.addWidget(self.latex_radio)
        
        latex_desc = QLabel("LaTeX source for academic and technical CVs")
        latex_desc.setStyleSheet("color: #6c757d; font-size: 11px; margin-left: 20px;")
        latex_layout.addWidget(latex_desc)
        latex_layout.addStretch()
        
        format_layout.addLayout(latex_layout)
        
        # JSON option
        json_layout = QHBoxLayout()
        self.json_radio = QRadioButton("JSON")
        self.format_group.addButton(self.json_radio, 3)
        json_layout.addWidget(self.json_radio)
        
        json_desc = QLabel("Structured data format for developers and integration")
        json_desc.setStyleSheet("color: #6c757d; font-size: 11px; margin-left: 20px;")
        json_layout.addWidget(json_desc)
        json_layout.addStretch()
        
        format_layout.addLayout(json_layout)
        
        # Markdown option
        md_layout = QHBoxLayout()
        self.markdown_radio = QRadioButton("Markdown")
        self.format_group.addButton(self.markdown_radio, 4)
        md_layout.addWidget(self.markdown_radio)
        
        md_desc = QLabel("Plain text format for GitHub and documentation")
        md_desc.setStyleSheet("color: #6c757d; font-size: 11px; margin-left: 20px;")
        md_layout.addWidget(md_desc)
        md_layout.addStretch()
        
        format_layout.addLayout(md_layout)
        
        layout.addWidget(format_group)
        
        # Connect format change
        self.format_group.buttonClicked.connect(self.on_format_changed)
        
        # Template selection
        template_group = QGroupBox("Template")
        template_layout = QFormLayout(template_group)
        
        self.template_combo = QComboBox()
        self.template_combo.addItems(["Minimal", "Elegant", "Modern", "Creative"])
        template_layout.addRow("Template:", self.template_combo)
        
        layout.addWidget(template_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "Format")
    
    def create_pdf_settings_tab(self):
        """Create PDF-specific settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Quality settings
        quality_group = QGroupBox("Quality Settings")
        quality_layout = QFormLayout(quality_group)
        
        self.pdf_quality_combo = QComboBox()
        self.pdf_quality_combo.addItems(["Standard (150 DPI)", "High (300 DPI)", "Print (600 DPI)"])
        self.pdf_quality_combo.setCurrentIndex(1)
        quality_layout.addRow("Resolution:", self.pdf_quality_combo)
        
        self.pdf_compression_check = QCheckBox("Enable compression")
        self.pdf_compression_check.setChecked(True)
        quality_layout.addRow("Compression:", self.pdf_compression_check)
        
        layout.addWidget(quality_group)
        
        # Font settings
        font_group = QGroupBox("Font Settings")
        font_layout = QFormLayout(font_group)
        
        self.pdf_embed_fonts_check = QCheckBox("Embed fonts")
        self.pdf_embed_fonts_check.setChecked(True)
        font_layout.addRow("Font Embedding:", self.pdf_embed_fonts_check)
        
        layout.addWidget(font_group)
        
        # Security settings
        security_group = QGroupBox("Security (Optional)")
        security_layout = QFormLayout(security_group)
        
        self.pdf_password_edit = QLineEdit()
        self.pdf_password_edit.setEchoMode(QLineEdit.Password)
        self.pdf_password_edit.setPlaceholderText("Leave empty for no password")
        security_layout.addRow("Password:", self.pdf_password_edit)
        
        self.pdf_print_check = QCheckBox("Allow printing")
        self.pdf_print_check.setChecked(True)
        security_layout.addRow("Permissions:", self.pdf_print_check)
        
        self.pdf_copy_check = QCheckBox("Allow copying text")
        self.pdf_copy_check.setChecked(True)
        security_layout.addRow("", self.pdf_copy_check)
        
        layout.addWidget(security_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "PDF Settings")
    
    def create_docx_settings_tab(self):
        """Create DOCX-specific settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Document settings
        doc_group = QGroupBox("Document Settings")
        doc_layout = QFormLayout(doc_group)
        
        self.docx_page_size_combo = QComboBox()
        self.docx_page_size_combo.addItems(["A4", "Letter", "Legal"])
        doc_layout.addRow("Page Size:", self.docx_page_size_combo)
        
        self.docx_margins_combo = QComboBox()
        self.docx_margins_combo.addItems(["Normal (1\")", "Narrow (0.5\")", "Wide (1.5\")"])
        doc_layout.addRow("Margins:", self.docx_margins_combo)
        
        layout.addWidget(doc_group)
        
        # Formatting settings
        format_group = QGroupBox("Formatting")
        format_layout = QFormLayout(format_group)
        
        self.docx_styles_check = QCheckBox("Include document styles")
        self.docx_styles_check.setChecked(True)
        format_layout.addRow("Styles:", self.docx_styles_check)
        
        self.docx_headers_check = QCheckBox("Include headers and footers")
        format_layout.addRow("Headers:", self.docx_headers_check)
        
        layout.addWidget(format_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "Word Settings")
    
    def create_advanced_tab(self):
        """Create advanced settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Post-export actions
        actions_group = QGroupBox("Post-Export Actions")
        actions_layout = QVBoxLayout(actions_group)
        
        self.open_file_check = QCheckBox("Open file after export")
        self.open_file_check.setChecked(True)
        actions_layout.addWidget(self.open_file_check)
        
        self.open_folder_check = QCheckBox("Open containing folder")
        actions_layout.addWidget(self.open_folder_check)
        
        layout.addWidget(actions_group)
        
        # Backup settings
        backup_group = QGroupBox("Backup")
        backup_layout = QVBoxLayout(backup_group)
        
        self.create_backup_check = QCheckBox("Create backup of existing file")
        self.create_backup_check.setChecked(True)
        backup_layout.addWidget(self.create_backup_check)
        
        layout.addWidget(backup_group)
        
        # Export log
        log_group = QGroupBox("Export Log")
        log_layout = QVBoxLayout(log_group)
        
        self.export_log = QTextEdit()
        self.export_log.setMaximumHeight(100)
        self.export_log.setPlaceholderText("Export messages will appear here...")
        self.export_log.setReadOnly(True)
        log_layout.addWidget(self.export_log)
        
        layout.addWidget(log_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "Advanced")
    
    def load_settings(self):
        """Load saved export settings"""
        # Default export format
        default_format = self.config_manager.get_setting("export.default_format", "pdf")
        format_map = {
            "pdf": self.pdf_radio,
            "docx": self.docx_radio,
            "latex": self.latex_radio,
            "json": self.json_radio,
            "markdown": self.markdown_radio
        }
        
        if default_format in format_map:
            format_map[default_format].setChecked(True)
        
        # Default export directory
        default_dir = self.config_manager.get_setting("export.default_dir", "")
        if default_dir and Path(default_dir).exists():
            # Set default file path based on CV name
            if self.cv_data and self.cv_data.contact_info.full_name:
                name = self.cv_data.contact_info.full_name.replace(" ", "_")
                ext = self.get_file_extension()
                file_path = Path(default_dir) / f"{name}_CV{ext}"
                self.file_path_edit.setText(str(file_path))
        
        # Load other settings
        self.open_file_check.setChecked(
            self.config_manager.get_setting("export.open_file", True)
        )
        self.pdf_embed_fonts_check.setChecked(
            self.config_manager.get_setting("export.pdf_embed_fonts", True)
        )
    
    def on_format_changed(self):
        """Handle format selection change"""
        # Update file extension in path
        current_path = self.file_path_edit.text()
        if current_path:
            path = Path(current_path)
            new_ext = self.get_file_extension()
            new_path = path.with_suffix(new_ext)
            self.file_path_edit.setText(str(new_path))
    
    def get_file_extension(self) -> str:
        """Get file extension for selected format"""
        if self.pdf_radio.isChecked():
            return ".pdf"
        elif self.docx_radio.isChecked():
            return ".docx"
        elif self.latex_radio.isChecked():
            return ".tex"
        elif self.json_radio.isChecked():
            return ".json"
        elif self.markdown_radio.isChecked():
            return ".md"
        return ".pdf"
    
    def get_selected_format(self) -> str:
        """Get selected export format"""
        if self.pdf_radio.isChecked():
            return "pdf"
        elif self.docx_radio.isChecked():
            return "docx"
        elif self.latex_radio.isChecked():
            return "latex"
        elif self.json_radio.isChecked():
            return "json"
        elif self.markdown_radio.isChecked():
            return "markdown"
        return "pdf"
    
    def browse_export_location(self):
        """Browse for export file location"""
        format_name = self.get_selected_format().upper()
        ext = self.get_file_extension()
        
        # Suggest filename based on CV data
        suggested_name = "CV"
        if self.cv_data and self.cv_data.contact_info.full_name:
            name = self.cv_data.contact_info.full_name.replace(" ", "_")
            suggested_name = f"{name}_CV"
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            f"Export CV as {format_name}",
            f"{suggested_name}{ext}",
            f"{format_name} Files (*{ext});;All Files (*)"
        )
        
        if file_path:
            self.file_path_edit.setText(file_path)
    
    def preview_export(self):
        """Preview the export"""
        # This would show a preview dialog
        # For now, just show a message
        QMessageBox.information(
            self,
            "Preview",
            "Export preview is not implemented yet.\n\n"
            "The export will use the current template and settings."
        )
    
    def start_export(self):
        """Start the export process"""
        file_path = self.file_path_edit.text().strip()
        if not file_path:
            QMessageBox.warning(self, "Missing File Path", "Please specify an export file path.")
            return
        
        # Validate file path
        try:
            path = Path(file_path)
            path.parent.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            QMessageBox.critical(self, "Invalid Path", f"Cannot create export directory:\n{str(e)}")
            return
        
        # Check if file exists
        if Path(file_path).exists() and not self.create_backup_check.isChecked():
            reply = QMessageBox.question(
                self,
                "File Exists",
                f"The file '{file_path}' already exists.\n\nOverwrite it?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.No:
                return
        
        # Get export settings
        export_format = self.get_selected_format()
        settings = self.get_export_settings()
        
        # Show progress dialog
        progress = QProgressDialog("Exporting CV...", "Cancel", 0, 100, self)
        progress.setWindowModality(Qt.WindowModal)
        progress.setMinimumDuration(0)
        progress.show()
        
        # Start export thread
        exporter = self.exporters[export_format]
        self.export_thread = ExportWorkerThread(exporter, self.cv_data, file_path, settings)
        
        # Connect signals
        self.export_thread.export_finished.connect(self.on_export_finished)
        self.export_thread.export_error.connect(self.on_export_error)
        self.export_thread.export_progress.connect(progress.setValue)
        self.export_thread.finished.connect(progress.close)
        
        # Handle cancel
        progress.canceled.connect(self.export_thread.terminate)
        
        self.export_thread.start()
    
    def get_export_settings(self) -> dict:
        """Get export settings dictionary"""
        settings = {}
        
        # Template
        template_map = {
            "Minimal": "minimal",
            "Elegant": "elegant",
            "Modern": "modern",
            "Creative": "creative"
        }
        settings['template'] = template_map.get(self.template_combo.currentText(), "minimal")
        
        # PDF settings
        if self.pdf_radio.isChecked():
            quality_map = {
                "Standard (150 DPI)": 150,
                "High (300 DPI)": 300,
                "Print (600 DPI)": 600
            }
            settings['dpi'] = quality_map.get(self.pdf_quality_combo.currentText(), 300)
            settings['compress'] = self.pdf_compression_check.isChecked()
            settings['embed_fonts'] = self.pdf_embed_fonts_check.isChecked()
            settings['password'] = self.pdf_password_edit.text()
            settings['allow_print'] = self.pdf_print_check.isChecked()
            settings['allow_copy'] = self.pdf_copy_check.isChecked()
        
        # DOCX settings
        elif self.docx_radio.isChecked():
            settings['page_size'] = self.docx_page_size_combo.currentText().split()[0].lower()
            settings['include_styles'] = self.docx_styles_check.isChecked()
            settings['include_headers'] = self.docx_headers_check.isChecked()
        
        # Post-export actions
        settings['open_file'] = self.open_file_check.isChecked()
        settings['open_folder'] = self.open_folder_check.isChecked()
        settings['create_backup'] = self.create_backup_check.isChecked()
        
        return settings
    
    def on_export_finished(self, file_path: str):
        """Handle export completion"""
        self.export_log.append(f"Export completed successfully: {file_path}")
        
        # Post-export actions
        settings = self.get_export_settings()
        
        if settings.get('open_file', False):
            try:
                import os
                import platform
                
                if platform.system() == "Windows":
                    os.startfile(file_path)
                elif platform.system() == "Darwin":  # macOS
                    os.system(f"open '{file_path}'")
                else:  # Linux
                    os.system(f"xdg-open '{file_path}'")
                    
            except Exception as e:
                logger.warning(f"Could not open exported file: {e}")
        
        if settings.get('open_folder', False):
            try:
                import os
                import platform
                
                folder_path = str(Path(file_path).parent)
                
                if platform.system() == "Windows":
                    os.startfile(folder_path)
                elif platform.system() == "Darwin":  # macOS
                    os.system(f"open '{folder_path}'")
                else:  # Linux
                    os.system(f"xdg-open '{folder_path}'")
                    
            except Exception as e:
                logger.warning(f"Could not open export folder: {e}")
        
        QMessageBox.information(
            self,
            "Export Successful",
            f"CV exported successfully to:\n{file_path}"
        )
        
        self.accept()
    
    def on_export_error(self, error_message: str):
        """Handle export error"""
        self.export_log.append(f"Export failed: {error_message}")
        
        QMessageBox.critical(
            self,
            "Export Error",
            f"Failed to export CV:\n\n{error_message}"
        )
    
    def save_settings(self):
        """Save current export settings"""
        self.config_manager.set_setting("export.default_format", self.get_selected_format())
        
        file_path = self.file_path_edit.text()
        if file_path:
            export_dir = str(Path(file_path).parent)
            self.config_manager.set_setting("export.default_dir", export_dir)
        
        self.config_manager.set_setting("export.open_file", self.open_file_check.isChecked())
        self.config_manager.set_setting("export.pdf_embed_fonts", self.pdf_embed_fonts_check.isChecked())
        
        self.config_manager.save_config()
    
    def closeEvent(self, event):
        """Handle dialog close"""
        self.save_settings()
        
        if self.export_thread and self.export_thread.isRunning():
            self.export_thread.terminate()
            self.export_thread.wait()
        
        super().closeEvent(event)
