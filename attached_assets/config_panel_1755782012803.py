"""
Configuration panel widget
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QComboBox, QPushButton, QColorDialog, QSpinBox,
                              QGroupBox, QFileDialog, QCheckBox, QSlider,
                              QFrame, QMessageBox)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QColor, QPixmap

logger = logging.getLogger(__name__)

class ConfigPanel(QWidget):
    """Configuration panel for CV customization"""
    
    template_changed = Signal(str)
    settings_changed = Signal(dict)
    photo_uploaded = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.current_settings = self.get_default_settings()
        self.init_ui()
    
    def get_default_settings(self):
        """Get default settings"""
        return {
            'template': 'minimal',
            'accent_color': '#3498db',
            'font_size': 12,
            'language': 'en',
            'include_photo': True,
            'photo_position': 'top-right',
            'margins': 20,
            'line_spacing': 1.2
        }
    
    def init_ui(self):
        """Initialize user interface"""
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        
        # Header
        header_label = QLabel("Configuration")
        header_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2c3e50;")
        layout.addWidget(header_label)
        
        # Template section
        template_group = QGroupBox("Template")
        template_layout = QVBoxLayout(template_group)
        
        self.template_combo = QComboBox()
        self.template_combo.addItems(["Minimal", "Elegant", "Modern", "Classic"])
        self.template_combo.setCurrentText("Minimal")
        self.template_combo.currentTextChanged.connect(self.on_template_changed)
        template_layout.addWidget(self.template_combo)
        
        layout.addWidget(template_group)
        
        # Appearance section
        appearance_group = QGroupBox("Appearance")
        appearance_layout = QVBoxLayout(appearance_group)
        
        # Accent color
        color_layout = QHBoxLayout()
        color_layout.addWidget(QLabel("Accent Color:"))
        
        self.color_button = QPushButton()
        self.color_button.setFixedSize(40, 25)
        self.color_button.setStyleSheet(f"background-color: {self.current_settings['accent_color']}; border: 1px solid #ccc;")
        self.color_button.clicked.connect(self.choose_color)
        color_layout.addWidget(self.color_button)
        color_layout.addStretch()
        
        appearance_layout.addLayout(color_layout)
        
        # Font size
        font_layout = QHBoxLayout()
        font_layout.addWidget(QLabel("Font Size:"))
        
        self.font_size_spin = QSpinBox()
        self.font_size_spin.setRange(10, 16)
        self.font_size_spin.setValue(self.current_settings['font_size'])
        self.font_size_spin.setSuffix(" pt")
        self.font_size_spin.valueChanged.connect(self.on_settings_changed)
        font_layout.addWidget(self.font_size_spin)
        font_layout.addStretch()
        
        appearance_layout.addLayout(font_layout)
        
        layout.addWidget(appearance_group)
        
        # Language section
        language_group = QGroupBox("Language")
        language_layout = QVBoxLayout(language_group)
        
        self.language_combo = QComboBox()
        self.language_combo.addItems(["English", "Français"])
        self.language_combo.currentTextChanged.connect(self.on_language_changed)
        language_layout.addWidget(self.language_combo)
        
        layout.addWidget(language_group)
        
        # Photo section
        photo_group = QGroupBox("Profile Photo")
        photo_layout = QVBoxLayout(photo_group)
        
        # Include photo checkbox
        self.include_photo_check = QCheckBox("Include profile photo")
        self.include_photo_check.setChecked(self.current_settings['include_photo'])
        self.include_photo_check.toggled.connect(self.on_settings_changed)
        photo_layout.addWidget(self.include_photo_check)
        
        # Photo upload button
        self.photo_button = QPushButton("Upload Photo")
        self.photo_button.clicked.connect(self.upload_photo)
        photo_layout.addWidget(self.photo_button)
        
        # Photo position
        position_layout = QHBoxLayout()
        position_layout.addWidget(QLabel("Position:"))
        
        self.position_combo = QComboBox()
        self.position_combo.addItems(["Top Left", "Top Right", "Top Center"])
        self.position_combo.setCurrentText("Top Right")
        self.position_combo.currentTextChanged.connect(self.on_settings_changed)
        position_layout.addWidget(self.position_combo)
        
        photo_layout.addLayout(position_layout)
        
        layout.addWidget(photo_group)
        
        # Layout section
        layout_group = QGroupBox("Layout")
        layout_layout = QVBoxLayout(layout_group)
        
        # Margins
        margins_layout = QHBoxLayout()
        margins_layout.addWidget(QLabel("Margins:"))
        
        self.margins_spin = QSpinBox()
        self.margins_spin.setRange(10, 40)
        self.margins_spin.setValue(self.current_settings['margins'])
        self.margins_spin.setSuffix(" pt")
        self.margins_spin.valueChanged.connect(self.on_settings_changed)
        margins_layout.addWidget(self.margins_spin)
        margins_layout.addStretch()
        
        layout_layout.addLayout(margins_layout)
        
        # Line spacing
        spacing_layout = QHBoxLayout()
        spacing_layout.addWidget(QLabel("Line Spacing:"))
        
        self.spacing_slider = QSlider(Qt.Horizontal)
        self.spacing_slider.setRange(10, 20)  # 1.0 to 2.0 in increments of 0.1
        self.spacing_slider.setValue(int(self.current_settings['line_spacing'] * 10))
        self.spacing_slider.valueChanged.connect(self.on_spacing_changed)
        spacing_layout.addWidget(self.spacing_slider)
        
        self.spacing_label = QLabel(f"{self.current_settings['line_spacing']:.1f}")
        spacing_layout.addWidget(self.spacing_label)
        
        layout_layout.addLayout(spacing_layout)
        
        layout.addWidget(layout_group)
        
        # Add stretch to push everything to top
        layout.addStretch()
        
        # Reset button
        reset_button = QPushButton("Reset to Defaults")
        reset_button.clicked.connect(self.reset_to_defaults)
        layout.addWidget(reset_button)
    
    def on_template_changed(self, template_name):
        """Handle template change"""
        template_map = {
            "Minimal": "minimal",
            "Elegant": "elegant", 
            "Modern": "modern",
            "Classic": "classic"
        }
        
        template_key = template_map.get(template_name, "minimal")
        self.current_settings['template'] = template_key
        self.template_changed.emit(template_key)
    
    def choose_color(self):
        """Open color chooser dialog"""
        color = QColorDialog.getColor(QColor(self.current_settings['accent_color']), self)
        
        if color.isValid():
            color_hex = color.name()
            self.current_settings['accent_color'] = color_hex
            self.color_button.setStyleSheet(f"background-color: {color_hex}; border: 1px solid #ccc;")
            self.on_settings_changed()
    
    def on_language_changed(self, language_name):
        """Handle language change"""
        language_map = {
            "English": "en",
            "Français": "fr"
        }
        
        self.current_settings['language'] = language_map.get(language_name, "en")
        self.on_settings_changed()
    
    def on_spacing_changed(self, value):
        """Handle line spacing change"""
        spacing = value / 10.0
        self.current_settings['line_spacing'] = spacing
        self.spacing_label.setText(f"{spacing:.1f}")
        self.on_settings_changed()
    
    def upload_photo(self):
        """Upload profile photo"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Profile Photo",
            "",
            "Image Files (*.png *.jpg *.jpeg *.gif *.bmp)"
        )
        
        if file_path:
            try:
                # Validate image
                pixmap = QPixmap(file_path)
                if pixmap.isNull():
                    raise ValueError("Invalid image file")
                
                # Emit photo uploaded signal
                self.photo_uploaded.emit(file_path)
                self.photo_button.setText("Change Photo")
                
            except Exception as e:
                QMessageBox.critical(self, "Photo Error", f"Failed to load photo:\n{str(e)}")
    
    def on_settings_changed(self):
        """Handle settings change"""
        # Update current settings
        self.current_settings.update({
            'font_size': self.font_size_spin.value(),
            'include_photo': self.include_photo_check.isChecked(),
            'photo_position': self.position_combo.currentText().lower().replace(' ', '-'),
            'margins': self.margins_spin.value(),
            'line_spacing': self.spacing_slider.value() / 10.0
        })
        
        # Emit settings changed signal
        self.settings_changed.emit(self.current_settings)
    
    def reset_to_defaults(self):
        """Reset all settings to defaults"""
        self.current_settings = self.get_default_settings()
        
        # Update UI elements
        self.template_combo.setCurrentText("Minimal")
        self.color_button.setStyleSheet(f"background-color: {self.current_settings['accent_color']}; border: 1px solid #ccc;")
        self.font_size_spin.setValue(self.current_settings['font_size'])
        self.language_combo.setCurrentText("English")
        self.include_photo_check.setChecked(self.current_settings['include_photo'])
        self.position_combo.setCurrentText("Top Right")
        self.margins_spin.setValue(self.current_settings['margins'])
        self.spacing_slider.setValue(int(self.current_settings['line_spacing'] * 10))
        
        # Emit signals
        self.template_changed.emit(self.current_settings['template'])
        self.settings_changed.emit(self.current_settings)
    
    def get_template(self):
        """Get current template"""
        return self.current_settings['template']
    
    def get_language(self):
        """Get current language"""
        return self.current_settings['language']
    
    def get_settings(self):
        """Get current settings"""
        return self.current_settings.copy()
