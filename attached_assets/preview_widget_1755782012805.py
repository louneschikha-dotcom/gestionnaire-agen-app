"""
CV preview widget
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QScrollArea, QLabel, 
                              QHBoxLayout, QPushButton, QFrame)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter, QFont

from templates.template_manager import TemplateManager

logger = logging.getLogger(__name__)

class PreviewWidget(QWidget):
    """Widget for CV preview display"""
    
    def __init__(self):
        super().__init__()
        self.template_manager = TemplateManager()
        self.current_cv_data = None
        self.current_template = "minimal"
        self.current_settings = {}
        
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface"""
        layout = QVBoxLayout(self)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("CV Preview")
        title_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2c3e50;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Zoom controls
        zoom_out_btn = QPushButton("−")
        zoom_out_btn.setFixedSize(30, 30)
        zoom_out_btn.clicked.connect(self.zoom_out)
        header_layout.addWidget(zoom_out_btn)
        
        self.zoom_label = QLabel("100%")
        self.zoom_label.setAlignment(Qt.AlignCenter)
        self.zoom_label.setFixedWidth(50)
        header_layout.addWidget(self.zoom_label)
        
        zoom_in_btn = QPushButton("+")
        zoom_in_btn.setFixedSize(30, 30)
        zoom_in_btn.clicked.connect(self.zoom_in)
        header_layout.addWidget(zoom_in_btn)
        
        layout.addLayout(header_layout)
        
        # Scroll area for preview
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setAlignment(Qt.AlignCenter)
        
        # Preview container
        self.preview_container = QFrame()
        self.preview_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 4px;
            }
        """)
        
        self.preview_layout = QVBoxLayout(self.preview_container)
        self.preview_layout.setContentsMargins(20, 20, 20, 20)
        
        # Empty state label
        self.empty_label = QLabel("No CV content to preview.\nProcess CV text to see preview.")
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("color: #95a5a6; font-size: 14px; font-style: italic;")
        self.preview_layout.addWidget(self.empty_label)
        
        self.scroll_area.setWidget(self.preview_container)
        layout.addWidget(self.scroll_area)
        
        # Zoom level
        self.zoom_level = 1.0
    
    def zoom_in(self):
        """Zoom in preview"""
        if self.zoom_level < 2.0:
            self.zoom_level += 0.1
            self.update_zoom()
    
    def zoom_out(self):
        """Zoom out preview"""
        if self.zoom_level > 0.5:
            self.zoom_level -= 0.1
            self.update_zoom()
    
    def update_zoom(self):
        """Update zoom level"""
        self.zoom_label.setText(f"{int(self.zoom_level * 100)}%")
        
        # Apply zoom transformation
        transform = f"scale({self.zoom_level})"
        self.preview_container.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 4px;
                transform: {transform};
            }}
        """)
    
    def set_template(self, template_name):
        """Set CV template"""
        self.current_template = template_name
        self.refresh_preview()
    
    def update_settings(self, settings):
        """Update display settings"""
        self.current_settings = settings
        self.refresh_preview()
    
    def update_cv(self, cv_data, template_name=None, settings=None):
        """Update CV content"""
        self.current_cv_data = cv_data
        if template_name:
            self.current_template = template_name
        if settings:
            self.current_settings = settings
        
        self.refresh_preview()
    
    def refresh_preview(self):
        """Refresh preview display"""
        # Clear existing content
        self.clear_preview_content()
        
        if not self.current_cv_data or not self.current_cv_data.has_content():
            self.show_empty_state()
            return
        
        # Hide empty label
        self.empty_label.hide()
        
        # Generate preview using template
        try:
            template = self.template_manager.get_template(self.current_template)
            preview_content = template.generate_preview(self.current_cv_data, self.current_settings)
            
            # Add content to preview
            self.add_preview_content(preview_content)
            
        except Exception as e:
            logger.error(f"Failed to generate preview: {e}")
            self.show_error_state(str(e))
    
    def clear_preview_content(self):
        """Clear preview content except empty label"""
        for i in reversed(range(self.preview_layout.count())):
            item = self.preview_layout.itemAt(i)
            if item and item.widget() != self.empty_label:
                widget = item.widget()
                if widget:  # Check if widget is not None
                    self.preview_layout.removeWidget(widget)
                    widget.deleteLater()
    
    def show_empty_state(self):
        """Show empty state"""
        self.empty_label.show()
    
    def show_error_state(self, error_message):
        """Show error state"""
        self.empty_label.setText(f"Preview Error:\n{error_message}")
        self.empty_label.show()
    
    def add_preview_content(self, content_widgets):
        """Add content widgets to preview"""
        for widget in content_widgets:
            self.preview_layout.addWidget(widget)
        
        # Add stretch to push content to top
        self.preview_layout.addStretch()
    
    def clear(self):
        """Clear all preview content"""
        self.current_cv_data = None
        self.clear_preview_content()
        self.show_empty_state()

class CVSectionWidget(QWidget):
    """Widget for displaying CV sections"""
    
    def __init__(self, title, content):
        super().__init__()
        self.init_ui(title, content)
    
    def init_ui(self, title, content):
        """Initialize section UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 20)
        
        # Section title
        title_label = QLabel(title.upper())
        title_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 14px;
                color: #2c3e50;
                border-bottom: 2px solid #3498db;
                padding-bottom: 5px;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(title_label)
        
        # Section content
        if isinstance(content, str):
            content_label = QLabel(content)
            content_label.setWordWrap(True)
            content_label.setStyleSheet("font-size: 12px; line-height: 1.4; color: #34495e;")
            layout.addWidget(content_label)
        elif isinstance(content, list):
            for item in content:
                item_label = QLabel(f"• {item}")
                item_label.setWordWrap(True)
                item_label.setStyleSheet("font-size: 12px; line-height: 1.4; color: #34495e; margin-left: 10px;")
                layout.addWidget(item_label)
