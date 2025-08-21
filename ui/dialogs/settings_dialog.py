"""
Settings Dialog
Comprehensive application settings and preferences dialog
"""

import logging
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QFormLayout, QComboBox, QCheckBox, QSpinBox, QLineEdit,
    QPushButton, QLabel, QGroupBox, QFileDialog, QMessageBox,
    QSlider, QColorDialog, QFontDialog, QListWidget, QListWidgetItem,
    QTextEdit, QButtonGroup, QRadioButton
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QColor

from utils.config_manager import ConfigManager
from utils.theme_manager import ThemeManager

logger = logging.getLogger(__name__)

class SettingsDialog(QDialog):
    """Comprehensive settings dialog"""
    
    # Signals
    settings_changed = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.config_manager = ConfigManager()
        self.theme_manager = ThemeManager()
        
        self.setWindowTitle("Settings - CVGenius Pro")
        self.setModal(True)
        self.resize(600, 500)
        
        self.setup_ui()
        self.load_settings()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        
        # Tab widget for different setting categories
        self.tab_widget = QTabWidget()
        
        # Create tabs
        self.create_general_tab()
        self.create_appearance_tab()
        self.create_ai_tab()
        self.create_export_tab()
        self.create_advanced_tab()
        
        layout.addWidget(self.tab_widget)
        
        # Button box
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.reset_button = QPushButton("Reset to Defaults")
        self.reset_button.clicked.connect(self.reset_to_defaults)
        button_layout.addWidget(self.reset_button)
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)
        
        self.ok_button = QPushButton("OK")
        self.ok_button.setDefault(True)
        self.ok_button.clicked.connect(self.accept_settings)
        button_layout.addWidget(self.ok_button)
        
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
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 7px;
                padding: 0 5px 0 5px;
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
    
    def create_general_tab(self):
        """Create general settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Application settings
        app_group = QGroupBox("Application")
        app_layout = QFormLayout(app_group)
        
        self.language_combo = QComboBox()
        self.language_combo.addItems(["English", "Français"])
        app_layout.addRow("Language:", self.language_combo)
        
        self.startup_check = QCheckBox("Check for updates on startup")
        app_layout.addRow("Updates:", self.startup_check)
        
        self.autosave_check = QCheckBox("Enable auto-save")
        app_layout.addRow("Auto-save:", self.autosave_check)
        
        self.autosave_interval = QSpinBox()
        self.autosave_interval.setRange(1, 60)
        self.autosave_interval.setSuffix(" minutes")
        app_layout.addRow("Auto-save interval:", self.autosave_interval)
        
        layout.addWidget(app_group)
        
        # File handling
        file_group = QGroupBox("File Handling")
        file_layout = QFormLayout(file_group)
        
        self.backup_check = QCheckBox("Create backup files")
        file_layout.addRow("Backup:", self.backup_check)
        
        self.max_backups = QSpinBox()
        self.max_backups.setRange(1, 50)
        self.max_backups.setSuffix(" files")
        file_layout.addRow("Max backup files:", self.max_backups)
        
        # Default save directory
        dir_layout = QHBoxLayout()
        self.save_dir_edit = QLineEdit()
        self.save_dir_edit.setReadOnly(True)
        dir_layout.addWidget(self.save_dir_edit)
        
        browse_btn = QPushButton("Browse...")
        browse_btn.clicked.connect(self.browse_save_directory)
        dir_layout.addWidget(browse_btn)
        
        file_layout.addRow("Default save directory:", dir_layout)
        
        layout.addWidget(file_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "General")
    
    def create_appearance_tab(self):
        """Create appearance settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Theme settings
        theme_group = QGroupBox("Theme")
        theme_layout = QFormLayout(theme_group)
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Light", "Dark", "Auto"])
        theme_layout.addRow("Application theme:", self.theme_combo)
        
        layout.addWidget(theme_group)
        
        # Font settings
        font_group = QGroupBox("Fonts")
        font_layout = QFormLayout(font_group)
        
        # UI Font
        ui_font_layout = QHBoxLayout()
        self.ui_font_label = QLabel("System Default")
        ui_font_layout.addWidget(self.ui_font_label)
        ui_font_layout.addStretch()
        
        ui_font_btn = QPushButton("Change...")
        ui_font_btn.clicked.connect(self.change_ui_font)
        ui_font_layout.addWidget(ui_font_btn)
        
        font_layout.addRow("Interface font:", ui_font_layout)
        
        # Editor Font
        editor_font_layout = QHBoxLayout()
        self.editor_font_label = QLabel("Consolas, 11pt")
        editor_font_layout.addWidget(self.editor_font_label)
        editor_font_layout.addStretch()
        
        editor_font_btn = QPushButton("Change...")
        editor_font_btn.clicked.connect(self.change_editor_font)
        editor_font_layout.addWidget(editor_font_btn)
        
        font_layout.addRow("Editor font:", editor_font_layout)
        
        layout.addWidget(font_group)
        
        # Preview settings
        preview_group = QGroupBox("Preview")
        preview_layout = QFormLayout(preview_group)
        
        self.preview_zoom = QSlider(Qt.Horizontal)
        self.preview_zoom.setRange(50, 200)
        self.preview_zoom.setValue(100)
        self.preview_zoom.valueChanged.connect(self.update_zoom_label)
        
        zoom_layout = QHBoxLayout()
        zoom_layout.addWidget(self.preview_zoom)
        self.zoom_label = QLabel("100%")
        zoom_layout.addWidget(self.zoom_label)
        
        preview_layout.addRow("Default zoom:", zoom_layout)
        
        self.high_quality_check = QCheckBox("High quality preview rendering")
        preview_layout.addRow("Quality:", self.high_quality_check)
        
        layout.addWidget(preview_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "Appearance")
    
    def create_ai_tab(self):
        """Create AI settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # AI Processing
        ai_group = QGroupBox("AI Processing")
        ai_layout = QFormLayout(ai_group)
        
        self.ai_model_combo = QComboBox()
        self.ai_model_combo.addItems(["en_core_web_sm", "en_core_web_md", "en_core_web_lg"])
        ai_layout.addRow("English model:", self.ai_model_combo)
        
        self.ai_confidence = QSlider(Qt.Horizontal)
        self.ai_confidence.setRange(0, 100)
        self.ai_confidence.setValue(70)
        self.ai_confidence.valueChanged.connect(self.update_confidence_label)
        
        confidence_layout = QHBoxLayout()
        confidence_layout.addWidget(self.ai_confidence)
        self.confidence_label = QLabel("70%")
        confidence_layout.addWidget(self.confidence_label)
        
        ai_layout.addRow("Confidence threshold:", confidence_layout)
        
        self.auto_correct_check = QCheckBox("Auto-correct obvious errors")
        ai_layout.addRow("Corrections:", self.auto_correct_check)
        
        layout.addWidget(ai_group)
        
        # Language processing
        lang_group = QGroupBox("Language Processing")
        lang_layout = QFormLayout(lang_group)
        
        self.primary_lang_combo = QComboBox()
        self.primary_lang_combo.addItems(["English", "French", "Spanish", "German"])
        lang_layout.addRow("Primary language:", self.primary_lang_combo)
        
        self.detect_lang_check = QCheckBox("Auto-detect language")
        lang_layout.addRow("Detection:", self.detect_lang_check)
        
        layout.addWidget(lang_group)
        
        # Content suggestions
        suggestions_group = QGroupBox("Content Suggestions")
        suggestions_layout = QFormLayout(suggestions_group)
        
        self.suggest_skills_check = QCheckBox("Suggest relevant skills")
        suggestions_layout.addRow("Skills:", self.suggest_skills_check)
        
        self.suggest_keywords_check = QCheckBox("Suggest industry keywords")
        suggestions_layout.addRow("Keywords:", self.suggest_keywords_check)
        
        self.improve_grammar_check = QCheckBox("Suggest grammar improvements")
        suggestions_layout.addRow("Grammar:", self.improve_grammar_check)
        
        layout.addWidget(suggestions_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "AI & Language")
    
    def create_export_tab(self):
        """Create export settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Default export format
        format_group = QGroupBox("Default Export Format")
        format_layout = QVBoxLayout(format_group)
        
        self.format_group = QButtonGroup()
        
        self.pdf_radio = QRadioButton("PDF")
        self.pdf_radio.setChecked(True)
        self.format_group.addButton(self.pdf_radio)
        format_layout.addWidget(self.pdf_radio)
        
        self.docx_radio = QRadioButton("Microsoft Word (DOCX)")
        self.format_group.addButton(self.docx_radio)
        format_layout.addWidget(self.docx_radio)
        
        self.latex_radio = QRadioButton("LaTeX")
        self.format_group.addButton(self.latex_radio)
        format_layout.addWidget(self.latex_radio)
        
        layout.addWidget(format_group)
        
        # PDF settings
        pdf_group = QGroupBox("PDF Export Settings")
        pdf_layout = QFormLayout(pdf_group)
        
        self.pdf_quality_combo = QComboBox()
        self.pdf_quality_combo.addItems(["Standard", "High", "Print"])
        pdf_layout.addRow("Quality:", self.pdf_quality_combo)
        
        self.pdf_embed_fonts_check = QCheckBox("Embed fonts")
        pdf_layout.addRow("Fonts:", self.pdf_embed_fonts_check)
        
        self.pdf_compression_check = QCheckBox("Enable compression")
        pdf_layout.addRow("Compression:", self.pdf_compression_check)
        
        layout.addWidget(pdf_group)
        
        # Export directory
        dir_group = QGroupBox("Export Directory")
        dir_layout = QFormLayout(dir_group)
        
        export_dir_layout = QHBoxLayout()
        self.export_dir_edit = QLineEdit()
        self.export_dir_edit.setReadOnly(True)
        export_dir_layout.addWidget(self.export_dir_edit)
        
        export_browse_btn = QPushButton("Browse...")
        export_browse_btn.clicked.connect(self.browse_export_directory)
        export_dir_layout.addWidget(export_browse_btn)
        
        dir_layout.addRow("Default export directory:", export_dir_layout)
        
        self.auto_open_check = QCheckBox("Open exported file automatically")
        dir_layout.addRow("Auto-open:", self.auto_open_check)
        
        layout.addWidget(dir_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "Export")
    
    def create_advanced_tab(self):
        """Create advanced settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Performance
        perf_group = QGroupBox("Performance")
        perf_layout = QFormLayout(perf_group)
        
        self.cache_check = QCheckBox("Enable template caching")
        perf_layout.addRow("Caching:", self.cache_check)
        
        self.parallel_check = QCheckBox("Enable parallel processing")
        perf_layout.addRow("Processing:", self.parallel_check)
        
        self.memory_limit = QSpinBox()
        self.memory_limit.setRange(512, 8192)
        self.memory_limit.setSuffix(" MB")
        perf_layout.addRow("Memory limit:", self.memory_limit)
        
        layout.addWidget(perf_group)
        
        # Logging
        log_group = QGroupBox("Logging")
        log_layout = QFormLayout(log_group)
        
        self.log_level_combo = QComboBox()
        self.log_level_combo.addItems(["ERROR", "WARNING", "INFO", "DEBUG"])
        log_layout.addRow("Log level:", self.log_level_combo)
        
        self.log_file_check = QCheckBox("Save logs to file")
        log_layout.addRow("File logging:", self.log_file_check)
        
        layout.addWidget(log_group)
        
        # Security
        security_group = QGroupBox("Security & Privacy")
        security_layout = QFormLayout(security_group)
        
        self.clear_temp_check = QCheckBox("Clear temporary files on exit")
        security_layout.addRow("Cleanup:", self.clear_temp_check)
        
        self.analytics_check = QCheckBox("Send anonymous usage analytics")
        security_layout.addRow("Analytics:", self.analytics_check)
        
        layout.addWidget(security_group)
        
        # Reset button
        reset_group = QGroupBox("Reset")
        reset_layout = QVBoxLayout(reset_group)
        
        reset_desc = QLabel(
            "Reset all settings to their default values. This action cannot be undone."
        )
        reset_desc.setWordWrap(True)
        reset_desc.setStyleSheet("color: #6c757d; font-style: italic;")
        reset_layout.addWidget(reset_desc)
        
        reset_all_btn = QPushButton("Reset All Settings")
        reset_all_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        reset_all_btn.clicked.connect(self.confirm_reset_all)
        reset_layout.addWidget(reset_all_btn)
        
        layout.addWidget(reset_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "Advanced")
    
    def load_settings(self):
        """Load current settings into the dialog"""
        # General
        self.language_combo.setCurrentText(
            self.config_manager.get_setting("general.language", "English")
        )
        self.startup_check.setChecked(
            self.config_manager.get_setting("general.check_updates", True)
        )
        self.autosave_check.setChecked(
            self.config_manager.get_setting("general.autosave", True)
        )
        self.autosave_interval.setValue(
            self.config_manager.get_setting("general.autosave_interval", 5)
        )
        
        # File handling
        self.backup_check.setChecked(
            self.config_manager.get_setting("files.create_backups", True)
        )
        self.max_backups.setValue(
            self.config_manager.get_setting("files.max_backups", 10)
        )
        self.save_dir_edit.setText(
            self.config_manager.get_setting("files.default_save_dir", "")
        )
        
        # Appearance
        theme = self.config_manager.get_setting("appearance.theme", "light")
        theme_map = {"light": "Light", "dark": "Dark", "auto": "Auto"}
        self.theme_combo.setCurrentText(theme_map.get(theme, "Light"))
        
        self.preview_zoom.setValue(
            self.config_manager.get_setting("appearance.preview_zoom", 100)
        )
        self.high_quality_check.setChecked(
            self.config_manager.get_setting("appearance.high_quality_preview", True)
        )
        
        # AI
        self.ai_model_combo.setCurrentText(
            self.config_manager.get_setting("ai.english_model", "en_core_web_sm")
        )
        self.ai_confidence.setValue(
            self.config_manager.get_setting("ai.confidence_threshold", 70)
        )
        self.auto_correct_check.setChecked(
            self.config_manager.get_setting("ai.auto_correct", True)
        )
        
        # Export
        export_format = self.config_manager.get_setting("export.default_format", "pdf")
        if export_format == "pdf":
            self.pdf_radio.setChecked(True)
        elif export_format == "docx":
            self.docx_radio.setChecked(True)
        elif export_format == "latex":
            self.latex_radio.setChecked(True)
        
        self.pdf_quality_combo.setCurrentText(
            self.config_manager.get_setting("export.pdf_quality", "Standard")
        )
        self.pdf_embed_fonts_check.setChecked(
            self.config_manager.get_setting("export.pdf_embed_fonts", True)
        )
        self.export_dir_edit.setText(
            self.config_manager.get_setting("export.default_dir", "")
        )
        
        # Advanced
        self.cache_check.setChecked(
            self.config_manager.get_setting("advanced.enable_cache", True)
        )
        self.log_level_combo.setCurrentText(
            self.config_manager.get_setting("advanced.log_level", "INFO")
        )
    
    def save_settings(self):
        """Save settings from the dialog"""
        # General
        self.config_manager.set_setting("general.language", self.language_combo.currentText())
        self.config_manager.set_setting("general.check_updates", self.startup_check.isChecked())
        self.config_manager.set_setting("general.autosave", self.autosave_check.isChecked())
        self.config_manager.set_setting("general.autosave_interval", self.autosave_interval.value())
        
        # File handling
        self.config_manager.set_setting("files.create_backups", self.backup_check.isChecked())
        self.config_manager.set_setting("files.max_backups", self.max_backups.value())
        self.config_manager.set_setting("files.default_save_dir", self.save_dir_edit.text())
        
        # Appearance
        theme_map = {"Light": "light", "Dark": "dark", "Auto": "auto"}
        theme = theme_map.get(self.theme_combo.currentText(), "light")
        self.config_manager.set_setting("appearance.theme", theme)
        self.config_manager.set_setting("appearance.preview_zoom", self.preview_zoom.value())
        self.config_manager.set_setting("appearance.high_quality_preview", self.high_quality_check.isChecked())
        
        # AI
        self.config_manager.set_setting("ai.english_model", self.ai_model_combo.currentText())
        self.config_manager.set_setting("ai.confidence_threshold", self.ai_confidence.value())
        self.config_manager.set_setting("ai.auto_correct", self.auto_correct_check.isChecked())
        
        # Export
        if self.pdf_radio.isChecked():
            export_format = "pdf"
        elif self.docx_radio.isChecked():
            export_format = "docx"
        elif self.latex_radio.isChecked():
            export_format = "latex"
        else:
            export_format = "pdf"
        
        self.config_manager.set_setting("export.default_format", export_format)
        self.config_manager.set_setting("export.pdf_quality", self.pdf_quality_combo.currentText())
        self.config_manager.set_setting("export.pdf_embed_fonts", self.pdf_embed_fonts_check.isChecked())
        self.config_manager.set_setting("export.default_dir", self.export_dir_edit.text())
        
        # Advanced
        self.config_manager.set_setting("advanced.enable_cache", self.cache_check.isChecked())
        self.config_manager.set_setting("advanced.log_level", self.log_level_combo.currentText())
        
        # Save to file
        self.config_manager.save_config()
    
    def accept_settings(self):
        """Accept and save settings"""
        self.save_settings()
        self.settings_changed.emit()
        self.accept()
    
    def reset_to_defaults(self):
        """Reset current tab to defaults"""
        reply = QMessageBox.question(
            self,
            "Reset Settings",
            "Reset settings on current tab to defaults?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            current_index = self.tab_widget.currentIndex()
            if current_index == 0:  # General
                self.language_combo.setCurrentText("English")
                self.startup_check.setChecked(True)
                self.autosave_check.setChecked(True)
                self.autosave_interval.setValue(5)
            elif current_index == 1:  # Appearance
                self.theme_combo.setCurrentText("Light")
                self.preview_zoom.setValue(100)
                self.high_quality_check.setChecked(True)
            # Add more tabs as needed
    
    def confirm_reset_all(self):
        """Confirm reset all settings"""
        reply = QMessageBox.warning(
            self,
            "Reset All Settings",
            "This will reset ALL settings to their default values.\n\n"
            "This action cannot be undone. Are you sure?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.config_manager.reset_to_defaults()
            self.load_settings()
            QMessageBox.information(self, "Reset Complete", "All settings have been reset to defaults.")
    
    def browse_save_directory(self):
        """Browse for default save directory"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Default Save Directory",
            self.save_dir_edit.text()
        )
        
        if directory:
            self.save_dir_edit.setText(directory)
    
    def browse_export_directory(self):
        """Browse for default export directory"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Default Export Directory",
            self.export_dir_edit.text()
        )
        
        if directory:
            self.export_dir_edit.setText(directory)
    
    def change_ui_font(self):
        """Change UI font"""
        current_font = self.font()
        font, ok = QFontDialog.getFont(current_font, self)
        
        if ok:
            self.ui_font_label.setText(f"{font.family()}, {font.pointSize()}pt")
    
    def change_editor_font(self):
        """Change editor font"""
        current_font = QFont("Consolas", 11)
        font, ok = QFontDialog.getFont(current_font, self)
        
        if ok:
            self.editor_font_label.setText(f"{font.family()}, {font.pointSize()}pt")
    
    def update_zoom_label(self, value):
        """Update zoom percentage label"""
        self.zoom_label.setText(f"{value}%")
    
    def update_confidence_label(self, value):
        """Update confidence percentage label"""
        self.confidence_label.setText(f"{value}%")
