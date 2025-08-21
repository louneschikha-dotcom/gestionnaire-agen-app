"""
Navigation Panel Widget
Left sidebar for section navigation and quick actions
"""

import logging
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                               QPushButton, QListWidget, QListWidgetItem, 
                               QGroupBox, QFrame, QComboBox)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QIcon

from models.cv_data import CVData

logger = logging.getLogger(__name__)

class NavigationPanel(QWidget):
    """Navigation panel widget"""
    
    # Signals
    section_changed = Signal(str)
    template_changed = Signal(str)
    ai_process_requested = Signal()
    import_requested = Signal()
    export_requested = Signal()
    
    def __init__(self):
        super().__init__()
        self.current_cv_data = None
        self.setup_ui()
        self.setup_sections()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Panel title
        title_label = QLabel("Navigation")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Quick actions section
        self.create_quick_actions_section(layout)
        
        # Template selector
        self.create_template_section(layout)
        
        # Sections navigation
        self.create_sections_navigation(layout)
        
        # CV summary
        self.create_cv_summary_section(layout)
        
        # Add stretch to push everything to top
        layout.addStretch()
        
        # Apply styles
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
            }
            QPushButton {
                background-color: #ffffff;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                padding: 8px 12px;
                text-align: left;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #e9ecef;
                border-color: #adb5bd;
            }
            QPushButton:pressed {
                background-color: #dee2e6;
            }
            QListWidget {
                background-color: #ffffff;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                outline: none;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #f1f3f4;
            }
            QListWidget::item:selected {
                background-color: #007bff;
                color: white;
            }
            QListWidget::item:hover {
                background-color: #f8f9fa;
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
        """)
    
    def create_quick_actions_section(self, layout):
        """Create quick actions section"""
        group = QGroupBox("Quick Actions")
        group_layout = QVBoxLayout(group)
        
        # AI Process button
        self.ai_process_btn = QPushButton("🤖 AI Process Text")
        self.ai_process_btn.clicked.connect(self.ai_process_requested.emit)
        self.ai_process_btn.setToolTip("Process raw text with AI to extract CV information")
        group_layout.addWidget(self.ai_process_btn)
        
        # Import button
        self.import_btn = QPushButton("📁 Import File")
        self.import_btn.clicked.connect(self.import_requested.emit)
        self.import_btn.setToolTip("Import CV from DOCX or text file")
        group_layout.addWidget(self.import_btn)
        
        # Export button
        self.export_btn = QPushButton("💾 Export CV")
        self.export_btn.clicked.connect(self.export_requested.emit)
        self.export_btn.setToolTip("Export CV to various formats")
        group_layout.addWidget(self.export_btn)
        
        layout.addWidget(group)
    
    def create_template_section(self, layout):
        """Create template selector section"""
        group = QGroupBox("Template")
        group_layout = QVBoxLayout(group)
        
        self.template_combo = QComboBox()
        self.template_combo.addItems([
            "Minimal",
            "Elegant", 
            "Modern",
            "Creative"
        ])
        self.template_combo.currentTextChanged.connect(self.on_template_changed)
        
        group_layout.addWidget(self.template_combo)
        layout.addWidget(group)
    
    def create_sections_navigation(self, layout):
        """Create sections navigation"""
        group = QGroupBox("CV Sections")
        group_layout = QVBoxLayout(group)
        
        self.sections_list = QListWidget()
        self.sections_list.itemClicked.connect(self.on_section_clicked)
        
        group_layout.addWidget(self.sections_list)
        layout.addWidget(group)
    
    def create_cv_summary_section(self, layout):
        """Create CV summary section"""
        group = QGroupBox("CV Summary")
        group_layout = QVBoxLayout(group)
        
        self.summary_label = QLabel("No CV data loaded")
        self.summary_label.setWordWrap(True)
        self.summary_label.setStyleSheet("font-size: 11px; color: #6c757d;")
        
        group_layout.addWidget(self.summary_label)
        layout.addWidget(group)
    
    def setup_sections(self):
        """Setup CV sections list"""
        sections = [
            ("contact", "👤 Contact Info", "Personal contact information"),
            ("summary", "📝 Professional Summary", "Professional summary or objective"),
            ("experience", "💼 Work Experience", "Employment history"),
            ("education", "🎓 Education", "Educational background"),
            ("skills", "⚡ Skills", "Technical and soft skills"),
            ("projects", "🚀 Projects", "Personal and professional projects"),
            ("text_input", "📄 Raw Text Input", "Input raw CV text for AI processing")
        ]
        
        for section_id, title, description in sections:
            item = QListWidgetItem(title)
            item.setData(Qt.UserRole, section_id)
            item.setToolTip(description)
            self.sections_list.addItem(item)
        
        # Select first item by default
        if self.sections_list.count() > 0:
            self.sections_list.setCurrentRow(0)
    
    def on_section_clicked(self, item):
        """Handle section list item click"""
        section_id = item.data(Qt.UserRole)
        if section_id:
            self.section_changed.emit(section_id)
    
    def on_template_changed(self, template_name):
        """Handle template change"""
        # Convert display name to internal name
        template_map = {
            "Minimal": "minimal",
            "Elegant": "elegant",
            "Modern": "modern", 
            "Creative": "creative"
        }
        
        internal_name = template_map.get(template_name, "minimal")
        self.template_changed.emit(internal_name)
    
    def set_active_section(self, section_id: str):
        """Set active section"""
        for i in range(self.sections_list.count()):
            item = self.sections_list.item(i)
            if item.data(Qt.UserRole) == section_id:
                self.sections_list.setCurrentRow(i)
                break
    
    def set_cv_data(self, cv_data: CVData):
        """Set CV data and update UI"""
        self.current_cv_data = cv_data
        
        if cv_data:
            # Update template selector
            template_map = {
                "minimal": "Minimal",
                "elegant": "Elegant",
                "modern": "Modern",
                "creative": "Creative"
            }
            
            display_name = template_map.get(cv_data.template_name, "Minimal")
            index = self.template_combo.findText(display_name)
            if index >= 0:
                self.template_combo.blockSignals(True)
                self.template_combo.setCurrentIndex(index)
                self.template_combo.blockSignals(False)
            
            # Update summary
            self.update_cv_summary(cv_data)
    
    def update_cv_summary(self, cv_data: CVData):
        """Update CV summary display"""
        if not cv_data:
            self.summary_label.setText("No CV data loaded")
            return
        
        summary = cv_data.get_content_summary()
        
        summary_text = []
        
        if summary.get('has_contact'):
            summary_text.append(f"✓ Contact Info: {cv_data.contact_info.full_name}")
        else:
            summary_text.append("○ Contact Info: Missing")
        
        if summary.get('has_summary'):
            words = len(cv_data.professional_summary.split())
            summary_text.append(f"✓ Summary: {words} words")
        else:
            summary_text.append("○ Summary: Missing")
        
        summary_text.append(f"✓ Experience: {summary.get('experience_count', 0)} entries")
        summary_text.append(f"✓ Education: {summary.get('education_count', 0)} entries")
        summary_text.append(f"✓ Skills: {summary.get('skills_count', 0)} items")
        summary_text.append(f"✓ Projects: {summary.get('projects_count', 0)} entries")
        
        self.summary_label.setText("\n".join(summary_text))
