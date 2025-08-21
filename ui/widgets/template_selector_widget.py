"""
Template Selector Widget
Widget for selecting and previewing CV templates
"""

import logging
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, 
    QPushButton, QFrame, QScrollArea, QButtonGroup, QRadioButton
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QPixmap, QPainter, QColor

from templates.template_manager import TemplateManager

logger = logging.getLogger(__name__)

class TemplatePreviewCard(QFrame):
    """Template preview card widget"""
    
    def __init__(self, template_name: str, display_name: str, description: str):
        super().__init__()
        self.template_name = template_name
        self.display_name = display_name
        self.description = description
        self.is_selected = False
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup card UI"""
        self.setFixedSize(200, 280)
        self.setFrameStyle(QFrame.Box)
        self.setStyleSheet("""
            QFrame {
                border: 2px solid #dee2e6;
                border-radius: 8px;
                background-color: white;
                margin: 5px;
            }
            QFrame:hover {
                border-color: #007bff;
                box-shadow: 0 2px 8px rgba(0,123,255,0.2);
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)
        
        # Template preview image
        self.preview_label = QLabel()
        self.preview_label.setFixedHeight(150)
        self.preview_label.setStyleSheet("""
            QLabel {
                border: 1px solid #e9ecef;
                border-radius: 4px;
                background-color: #f8f9fa;
            }
        """)
        self.preview_label.setAlignment(Qt.AlignCenter)
        
        # Generate template preview
        self.generate_preview()
        
        layout.addWidget(self.preview_label)
        
        # Template name
        name_label = QLabel(self.display_name)
        name_font = QFont()
        name_font.setPointSize(12)
        name_font.setBold(True)
        name_label.setFont(name_font)
        name_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(name_label)
        
        # Description
        desc_label = QLabel(self.description)
        desc_label.setStyleSheet("color: #6c757d; font-size: 10px;")
        desc_label.setWordWrap(True)
        desc_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc_label)
        
        # Radio button
        self.radio_button = QRadioButton("Select this template")
        self.radio_button.setStyleSheet("font-size: 10px;")
        layout.addWidget(self.radio_button)
    
    def generate_preview(self):
        """Generate template preview image"""
        # Create a simple preview based on template style
        pixmap = QPixmap(180, 140)
        pixmap.fill(Qt.white)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Different styles for different templates
        if self.template_name == "minimal":
            self.draw_minimal_preview(painter)
        elif self.template_name == "elegant":
            self.draw_elegant_preview(painter)
        elif self.template_name == "modern":
            self.draw_modern_preview(painter)
        elif self.template_name == "creative":
            self.draw_creative_preview(painter)
        
        painter.end()
        self.preview_label.setPixmap(pixmap)
    
    def draw_minimal_preview(self, painter):
        """Draw minimal template preview"""
        painter.setPen(QColor("#333333"))
        
        # Header
        painter.drawText(10, 20, "John Doe")
        painter.drawText(10, 35, "Software Engineer")
        
        # Contact line
        painter.setPen(QColor("#666666"))
        painter.drawText(10, 50, "john@email.com | +1-555-0123")
        
        # Section header
        painter.setPen(QColor("#333333"))
        painter.drawLine(10, 65, 170, 65)
        painter.drawText(10, 80, "EXPERIENCE")
        
        # Content lines
        painter.setPen(QColor("#666666"))
        painter.drawText(10, 95, "Senior Developer")
        painter.drawText(10, 108, "Tech Company (2020-2023)")
        painter.drawText(10, 121, "• Key achievement line")
    
    def draw_elegant_preview(self, painter):
        """Draw elegant template preview"""
        # Header background
        painter.fillRect(0, 0, 180, 45, QColor("#2c3e50"))
        
        painter.setPen(QColor("white"))
        painter.drawText(10, 20, "John Doe")
        painter.drawText(10, 35, "Software Engineer")
        
        # Contact
        painter.setPen(QColor("#333333"))
        painter.drawText(10, 60, "john@email.com | +1-555-0123")
        
        # Section with accent color
        painter.setPen(QColor("#3498db"))
        painter.drawText(10, 80, "EXPERIENCE")
        painter.drawLine(10, 85, 170, 85)
        
        painter.setPen(QColor("#333333"))
        painter.drawText(10, 100, "Senior Developer")
        painter.drawText(10, 113, "Tech Company (2020-2023)")
    
    def draw_modern_preview(self, painter):
        """Draw modern template preview"""
        # Sidebar
        painter.fillRect(0, 0, 50, 140, QColor("#34495e"))
        
        # Main content
        painter.setPen(QColor("#2c3e50"))
        painter.drawText(60, 20, "JOHN DOE")
        painter.drawText(60, 35, "Software Engineer")
        
        painter.setPen(QColor("#7f8c8d"))
        painter.drawText(60, 50, "john@email.com")
        
        # Section in sidebar
        painter.setPen(QColor("white"))
        painter.drawText(5, 80, "SKILLS")
        painter.drawText(5, 95, "Python")
        painter.drawText(5, 108, "React")
        
        # Main section
        painter.setPen(QColor("#e74c3c"))
        painter.drawText(60, 70, "EXPERIENCE")
        painter.setPen(QColor("#2c3e50"))
        painter.drawText(60, 85, "Senior Developer")
    
    def draw_creative_preview(self, painter):
        """Draw creative template preview"""
        # Colorful header
        painter.fillRect(0, 0, 180, 35, QColor("#9b59b6"))
        
        painter.setPen(QColor("white"))
        painter.drawText(10, 20, "John Doe")
        painter.drawText(10, 30, "Software Engineer")
        
        # Accent elements
        painter.fillRect(10, 45, 30, 3, QColor("#e67e22"))
        painter.fillRect(50, 45, 20, 3, QColor("#f39c12"))
        painter.fillRect(80, 45, 25, 3, QColor("#27ae60"))
        
        painter.setPen(QColor("#2c3e50"))
        painter.drawText(10, 65, "EXPERIENCE")
        painter.drawText(10, 80, "Senior Developer")
        painter.drawText(10, 93, "Tech Company")
        
        # Skills boxes
        painter.fillRect(10, 105, 25, 15, QColor("#3498db"))
        painter.fillRect(40, 105, 30, 15, QColor("#e74c3c"))
        painter.fillRect(75, 105, 20, 15, QColor("#2ecc71"))
    
    def set_selected(self, selected: bool):
        """Set selection state"""
        self.is_selected = selected
        self.radio_button.setChecked(selected)
        
        if selected:
            self.setStyleSheet("""
                QFrame {
                    border: 2px solid #007bff;
                    border-radius: 8px;
                    background-color: #f8f9ff;
                    margin: 5px;
                }
            """)
        else:
            self.setStyleSheet("""
                QFrame {
                    border: 2px solid #dee2e6;
                    border-radius: 8px;
                    background-color: white;
                    margin: 5px;
                }
                QFrame:hover {
                    border-color: #007bff;
                }
            """)
    
    def mousePressEvent(self, event):
        """Handle mouse press to select template"""
        if event.button() == Qt.LeftButton:
            self.radio_button.setChecked(True)
        super().mousePressEvent(event)

class TemplateSelectorWidget(QWidget):
    """Widget for selecting CV templates"""
    
    # Signals
    template_selected = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.template_manager = TemplateManager()
        self.template_cards = {}
        self.current_template = "minimal"
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Title
        title_label = QLabel("Choose CV Template")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Description
        desc_label = QLabel(
            "Select a professional CV template that best represents your style. "
            "You can change the template at any time without losing your content."
        )
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #6c757d; font-style: italic;")
        desc_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc_label)
        
        # Template grid
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        grid_widget = QWidget()
        grid_layout = QGridLayout(grid_widget)
        grid_layout.setSpacing(15)
        
        # Create template cards
        templates = [
            ("minimal", "Minimal", "Clean and simple design focusing on content clarity"),
            ("elegant", "Elegant", "Professional layout with subtle design elements"),
            ("modern", "Modern", "Contemporary design with sidebar layout"),
            ("creative", "Creative", "Bold and colorful design for creative fields")
        ]
        
        # Radio button group for exclusive selection
        self.template_group = QButtonGroup()
        
        row, col = 0, 0
        for template_name, display_name, description in templates:
            card = TemplatePreviewCard(template_name, display_name, description)
            self.template_cards[template_name] = card
            
            # Add to button group
            self.template_group.addButton(card.radio_button)
            card.radio_button.toggled.connect(
                lambda checked, name=template_name: self.on_template_selected(name, checked)
            )
            
            grid_layout.addWidget(card, row, col)
            
            col += 1
            if col >= 2:  # 2 columns
                col = 0
                row += 1
        
        # Select default template
        self.set_selected_template("minimal")
        
        scroll_area.setWidget(grid_widget)
        layout.addWidget(scroll_area)
        
        # Apply button
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.apply_button = QPushButton("Apply Template")
        self.apply_button.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
        """)
        self.apply_button.clicked.connect(self.apply_template)
        button_layout.addWidget(self.apply_button)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
    
    def on_template_selected(self, template_name: str, checked: bool):
        """Handle template selection"""
        if checked:
            self.current_template = template_name
            
            # Update card selection states
            for name, card in self.template_cards.items():
                card.set_selected(name == template_name)
    
    def set_selected_template(self, template_name: str):
        """Set selected template"""
        self.current_template = template_name
        
        if template_name in self.template_cards:
            card = self.template_cards[template_name]
            card.radio_button.setChecked(True)
            card.set_selected(True)
            
            # Update other cards
            for name, other_card in self.template_cards.items():
                if name != template_name:
                    other_card.set_selected(False)
    
    def apply_template(self):
        """Apply selected template"""
        self.template_selected.emit(self.current_template)
    
    def get_selected_template(self) -> str:
        """Get currently selected template"""
        return self.current_template
