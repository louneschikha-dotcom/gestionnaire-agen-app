"""
Skill Dialog
Dialog for adding and editing individual skills
"""

import logging
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QLineEdit,
    QPushButton, QLabel, QComboBox, QSpinBox, QTextEdit, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from models.cv_data import Skill

logger = logging.getLogger(__name__)

class SkillDialog(QDialog):
    """Dialog for adding/editing skills"""
    
    def __init__(self, parent=None, category: str = "technical", skill: Skill = None):
        super().__init__(parent)
        self.category = category
        self.skill = skill or Skill()
        self.is_editing = skill is not None
        
        self.setWindowTitle(f"{'Edit' if self.is_editing else 'Add'} {category.title()} Skill")
        self.setModal(True)
        self.resize(400, 300)
        
        self.setup_ui()
        self.populate_fields()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        
        # Title
        title = "Edit Skill" if self.is_editing else "Add New Skill"
        title_label = QLabel(title)
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Form fields
        form_layout = QFormLayout()
        
        # Skill name
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText(self.get_name_placeholder())
        form_layout.addRow("Skill Name *:", self.name_edit)
        
        # Skill level
        self.level_combo = QComboBox()
        self.level_combo.addItems(self.get_level_options())
        form_layout.addRow("Proficiency Level:", self.level_combo)
        
        # Years of experience (for technical skills)
        if self.category == "technical":
            self.years_spin = QSpinBox()
            self.years_spin.setRange(0, 50)
            self.years_spin.setSuffix(" years")
            self.years_spin.setSpecialValueText("< 1 year")
            form_layout.addRow("Experience:", self.years_spin)
        
        # Additional notes (optional)
        self.notes_edit = QTextEdit()
        self.notes_edit.setMaximumHeight(80)
        self.notes_edit.setPlaceholderText("Additional notes or context (optional)...")
        form_layout.addRow("Notes:", self.notes_edit)
        
        layout.addLayout(form_layout)
        
        # Suggestions (category-specific)
        self.create_suggestions_section(layout)
        
        # Button box
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_btn)
        
        self.save_btn = QPushButton("Save" if self.is_editing else "Add")
        self.save_btn.setDefault(True)
        self.save_btn.clicked.connect(self.save_skill)
        button_layout.addWidget(self.save_btn)
        
        layout.addLayout(button_layout)
        
        # Apply styles
        self.setStyleSheet("""
            QLineEdit, QComboBox, QSpinBox, QTextEdit {
                border: 1px solid #ced4da;
                border-radius: 4px;
                padding: 6px 8px;
                font-size: 12px;
            }
            QLineEdit:focus, QComboBox:focus, QTextEdit:focus {
                border-color: #007bff;
                outline: none;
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
            QPushButton:pressed {
                background-color: #004085;
            }
            QListWidget {
                border: 1px solid #dee2e6;
                border-radius: 4px;
                background-color: #f8f9fa;
            }
            QListWidget::item {
                padding: 4px 8px;
                border: none;
            }
            QListWidget::item:hover {
                background-color: #e9ecef;
                cursor: pointer;
            }
        """)
    
    def create_suggestions_section(self, layout):
        """Create category-specific suggestions"""
        suggestions_label = QLabel("Suggestions:")
        suggestions_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(suggestions_label)
        
        from PySide6.QtWidgets import QListWidget, QListWidgetItem
        
        suggestions_list = QListWidget()
        suggestions_list.setMaximumHeight(120)
        
        suggestions = self.get_skill_suggestions()
        for suggestion in suggestions:
            item = QListWidgetItem(suggestion)
            suggestions_list.addItem(item)
        
        # Double-click to add suggestion
        suggestions_list.itemDoubleClicked.connect(self.on_suggestion_clicked)
        
        layout.addWidget(suggestions_list)
        
        # Instructions
        inst_label = QLabel("Double-click a suggestion to add it")
        inst_label.setStyleSheet("color: #6c757d; font-size: 11px; font-style: italic;")
        layout.addWidget(inst_label)
    
    def get_name_placeholder(self) -> str:
        """Get placeholder text for name field"""
        placeholders = {
            "technical": "e.g., Python, JavaScript, AWS",
            "soft": "e.g., Leadership, Communication, Problem Solving",
            "languages": "e.g., English, Spanish, French"
        }
        return placeholders.get(self.category, "Enter skill name")
    
    def get_level_options(self) -> list:
        """Get proficiency level options based on category"""
        if self.category == "languages":
            return ["Native", "Fluent", "Professional", "Conversational", "Basic"]
        else:
            return ["Expert", "Advanced", "Intermediate", "Beginner"]
    
    def get_skill_suggestions(self) -> list:
        """Get skill suggestions based on category"""
        suggestions = {
            "technical": [
                "Python", "JavaScript", "Java", "C++", "React", "Angular", "Vue.js",
                "Node.js", "Django", "Flask", "Spring", "Docker", "Kubernetes",
                "AWS", "Azure", "Google Cloud", "Git", "SQL", "MongoDB", "PostgreSQL",
                "Linux", "Windows Server", "HTML", "CSS", "TypeScript", "PHP",
                "Ruby", "Go", "Rust", "Swift", "Kotlin", "Flutter", "React Native",
                "TensorFlow", "PyTorch", "Machine Learning", "Data Science",
                "DevOps", "CI/CD", "Jenkins", "Terraform", "Ansible"
            ],
            "soft": [
                "Leadership", "Communication", "Teamwork", "Problem Solving",
                "Critical Thinking", "Time Management", "Project Management",
                "Adaptability", "Creativity", "Attention to Detail",
                "Customer Service", "Negotiation", "Presentation Skills",
                "Conflict Resolution", "Emotional Intelligence", "Initiative",
                "Mentoring", "Strategic Thinking", "Decision Making",
                "Collaboration", "Public Speaking", "Active Listening"
            ],
            "languages": [
                "English", "Spanish", "French", "German", "Italian", "Portuguese",
                "Chinese (Mandarin)", "Japanese", "Korean", "Arabic", "Russian",
                "Hindi", "Dutch", "Swedish", "Norwegian", "Danish", "Finnish"
            ]
        }
        return suggestions.get(self.category, [])
    
    def on_suggestion_clicked(self, item):
        """Handle suggestion click"""
        self.name_edit.setText(item.text())
    
    def populate_fields(self):
        """Populate fields with existing skill data"""
        if not self.skill:
            return
        
        self.name_edit.setText(self.skill.name)
        
        # Set level
        if self.skill.level:
            index = self.level_combo.findText(self.skill.level)
            if index >= 0:
                self.level_combo.setCurrentIndex(index)
        
        # Set years of experience (technical skills only)
        if self.category == "technical" and hasattr(self, 'years_spin'):
            if self.skill.years_experience is not None:
                self.years_spin.setValue(self.skill.years_experience)
    
    def save_skill(self):
        """Save skill data"""
        name = self.name_edit.text().strip()
        if not name:
            QMessageBox.warning(self, "Missing Information", "Please enter a skill name.")
            self.name_edit.setFocus()
            return
        
        # Update skill object
        self.skill.name = name
        self.skill.level = self.level_combo.currentText()
        self.skill.category = self.category
        
        # Set years of experience for technical skills
        if self.category == "technical" and hasattr(self, 'years_spin'):
            years = self.years_spin.value()
            self.skill.years_experience = years if years > 0 else None
        
        self.accept()
    
    def get_skill(self) -> Skill:
        """Get the skill object"""
        return self.skill
