"""
Preview Panel Widget
Right panel showing CV preview with zoom and template options
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QScrollArea, 
                               QLabel, QPushButton, QComboBox, QFrame, QSlider,
                               QSizePolicy)
from PySide6.QtCore import Qt, Signal, QTimer
from PySide6.QtGui import QFont, QPixmap, QPainter

from models.cv_data import CVData
from templates.template_manager import TemplateManager

logger = logging.getLogger(__name__)

class PreviewPanel(QWidget):
    """CV preview panel"""
    
    # Signals
    template_changed = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.current_cv_data = None
        self.current_template = "minimal"
        self.zoom_level = 1.0
        self.min_zoom = 0.5
        self.max_zoom = 2.0
        
        self.template_manager = TemplateManager()
        
        self.setup_ui()
        
        # Debounced refresh timer
        self.refresh_timer = QTimer()
        self.refresh_timer.setSingleShot(True)
        self.refresh_timer.timeout.connect(self.refresh_preview)
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Header section
        self.create_header_section(layout)
        
        # Preview area
        self.create_preview_area(layout)
        
        # Apply styles
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
            }
            QPushButton {
                background-color: #ffffff;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                padding: 6px 12px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #e9ecef;
                border-color: #adb5bd;
            }
            QPushButton:pressed {
                background-color: #dee2e6;
            }
            QPushButton:disabled {
                background-color: #f8f9fa;
                color: #6c757d;
                border-color: #dee2e6;
            }
            QComboBox {
                background-color: #ffffff;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                padding: 4px 8px;
                font-size: 12px;
            }
            QComboBox:hover {
                border-color: #adb5bd;
            }
            QSlider::groove:horizontal {
                border: 1px solid #dee2e6;
                height: 4px;
                background: #e9ecef;
                border-radius: 2px;
            }
            QSlider::handle:horizontal {
                background: #007bff;
                border: 1px solid #0056b3;
                width: 16px;
                margin: -6px 0;
                border-radius: 8px;
            }
            QSlider::handle:horizontal:hover {
                background: #0056b3;
            }
        """)
    
    def create_header_section(self, layout):
        """Create preview header with controls"""
        header_widget = QWidget()
        header_layout = QVBoxLayout(header_widget)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(8)
        
        # Title and template selector
        title_layout = QHBoxLayout()
        
        title_label = QLabel("Preview")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        
        # Template selector
        template_label = QLabel("Template:")
        template_label.setStyleSheet("font-size: 11px; color: #6c757d;")
        title_layout.addWidget(template_label)
        
        self.template_combo = QComboBox()
        self.template_combo.addItems(["Minimal", "Elegant", "Modern", "Creative"])
        self.template_combo.currentTextChanged.connect(self.on_template_changed)
        self.template_combo.setFixedWidth(120)
        title_layout.addWidget(self.template_combo)
        
        header_layout.addLayout(title_layout)
        
        # Zoom controls
        zoom_layout = QHBoxLayout()
        
        zoom_label = QLabel("Zoom:")
        zoom_label.setStyleSheet("font-size: 11px; color: #6c757d;")
        zoom_layout.addWidget(zoom_label)
        
        self.zoom_out_btn = QPushButton("−")
        self.zoom_out_btn.setFixedSize(24, 24)
        self.zoom_out_btn.clicked.connect(self.zoom_out)
        zoom_layout.addWidget(self.zoom_out_btn)
        
        self.zoom_slider = QSlider(Qt.Horizontal)
        self.zoom_slider.setRange(int(self.min_zoom * 100), int(self.max_zoom * 100))
        self.zoom_slider.setValue(int(self.zoom_level * 100))
        self.zoom_slider.valueChanged.connect(self.on_zoom_slider_changed)
        zoom_layout.addWidget(self.zoom_slider)
        
        self.zoom_in_btn = QPushButton("+")
        self.zoom_in_btn.setFixedSize(24, 24)
        self.zoom_in_btn.clicked.connect(self.zoom_in)
        zoom_layout.addWidget(self.zoom_in_btn)
        
        self.zoom_label = QLabel("100%")
        self.zoom_label.setFixedWidth(40)
        self.zoom_label.setAlignment(Qt.AlignCenter)
        self.zoom_label.setStyleSheet("font-size: 11px; color: #6c757d;")
        zoom_layout.addWidget(self.zoom_label)
        
        header_layout.addLayout(zoom_layout)
        
        layout.addWidget(header_widget)
    
    def create_preview_area(self, layout):
        """Create scrollable preview area"""
        # Scroll area
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area.setAlignment(Qt.AlignCenter)
        
        # Preview container
        self.preview_container = QFrame()
        self.preview_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #dee2e6;
                border-radius: 4px;
            }
        """)
        
        self.preview_layout = QVBoxLayout(self.preview_container)
        self.preview_layout.setContentsMargins(20, 20, 20, 20)
        self.preview_layout.setSpacing(15)
        
        # Empty state
        self.empty_label = QLabel("No CV content to preview")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("""
            QLabel {
                color: #6c757d;
                font-size: 14px;
                font-style: italic;
                padding: 40px;
            }
        """)
        self.preview_layout.addWidget(self.empty_label)
        
        self.scroll_area.setWidget(self.preview_container)
        layout.addWidget(self.scroll_area)
        
        # Set minimum size
        self.preview_container.setMinimumSize(350, 500)
    
    def set_cv_data(self, cv_data: CVData):
        """Set CV data for preview"""
        self.current_cv_data = cv_data
        
        if cv_data:
            self.current_template = cv_data.template_name
            self.update_template_selector()
        
        self.schedule_refresh()
    
    def set_template(self, template_name: str):
        """Set preview template"""
        self.current_template = template_name
        self.update_template_selector()
        self.schedule_refresh()
    
    def update_template_selector(self):
        """Update template selector to match current template"""
        template_map = {
            "minimal": "Minimal",
            "elegant": "Elegant", 
            "modern": "Modern",
            "creative": "Creative"
        }
        
        display_name = template_map.get(self.current_template, "Minimal")
        index = self.template_combo.findText(display_name)
        if index >= 0:
            self.template_combo.blockSignals(True)
            self.template_combo.setCurrentIndex(index)
            self.template_combo.blockSignals(False)
    
    def on_template_changed(self, template_name):
        """Handle template change from combo box"""
        template_map = {
            "Minimal": "minimal",
            "Elegant": "elegant",
            "Modern": "modern",
            "Creative": "creative"
        }
        
        internal_name = template_map.get(template_name, "minimal")
        if internal_name != self.current_template:
            self.current_template = internal_name
            self.template_changed.emit(internal_name)
            self.schedule_refresh()
    
    def zoom_in(self):
        """Zoom in preview"""
        new_zoom = min(self.zoom_level + 0.1, self.max_zoom)
        self.set_zoom_level(new_zoom)
    
    def zoom_out(self):
        """Zoom out preview"""
        new_zoom = max(self.zoom_level - 0.1, self.min_zoom)
        self.set_zoom_level(new_zoom)
    
    def on_zoom_slider_changed(self, value):
        """Handle zoom slider change"""
        new_zoom = value / 100.0
        self.set_zoom_level(new_zoom)
    
    def set_zoom_level(self, zoom_level):
        """Set zoom level"""
        self.zoom_level = zoom_level
        
        # Update slider
        self.zoom_slider.blockSignals(True)
        self.zoom_slider.setValue(int(zoom_level * 100))
        self.zoom_slider.blockSignals(False)
        
        # Update label
        self.zoom_label.setText(f"{int(zoom_level * 100)}%")
        
        # Update button states
        self.zoom_out_btn.setEnabled(zoom_level > self.min_zoom)
        self.zoom_in_btn.setEnabled(zoom_level < self.max_zoom)
        
        # Apply zoom to preview
        self.apply_zoom()
    
    def apply_zoom(self):
        """Apply zoom transformation to preview"""
        transform_style = f"""
            QFrame {{
                background-color: white;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                transform: scale({self.zoom_level});
            }}
        """
        self.preview_container.setStyleSheet(transform_style)
    
    def schedule_refresh(self):
        """Schedule preview refresh with debouncing"""
        self.refresh_timer.start(300)  # 300ms delay
    
    def refresh_preview(self):
        """Refresh preview content"""
        self.clear_preview()
        
        if not self.current_cv_data or not self.current_cv_data.has_content():
            self.show_empty_state()
            return
        
        try:
            # Hide empty label
            self.empty_label.hide()
            
            # Generate preview using template
            template = self.template_manager.get_template(self.current_template)
            preview_widgets = template.generate_preview_widgets(self.current_cv_data)
            
            # Add widgets to preview
            for widget in preview_widgets:
                self.preview_layout.addWidget(widget)
            
            # Add stretch to push content to top
            self.preview_layout.addStretch()
            
        except Exception as e:
            logger.error(f"Failed to generate preview: {e}", exc_info=True)
            self.show_error_state(str(e))
    
    def clear_preview(self):
        """Clear preview content"""
        # Remove all widgets except empty label
        for i in reversed(range(self.preview_layout.count())):
            item = self.preview_layout.itemAt(i)
            if item:
                widget = item.widget()
                if widget and widget != self.empty_label:
                    self.preview_layout.removeWidget(widget)
                    widget.deleteLater()
                elif item.spacerItem():
                    self.preview_layout.removeItem(item)
    
    def show_empty_state(self):
        """Show empty state message"""
        self.empty_label.setText("No CV content to preview\n\nCreate or import CV content to see preview here.")
        self.empty_label.show()
    
    def show_error_state(self, error_message):
        """Show error state"""
        self.empty_label.setText(f"Preview Error\n\n{error_message}")
        self.empty_label.show()
