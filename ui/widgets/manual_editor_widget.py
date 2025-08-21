"""
Manual Editor Widget
Comprehensive manual CV editing interface with form-based editing for all CV sections
"""

import logging
from typing import Dict, List, Any
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QScrollArea,
    QLineEdit, QTextEdit, QPushButton, QLabel, QGroupBox, QFrame,
    QGridLayout, QMessageBox, QStackedWidget, QComboBox, QCheckBox,
    QSpinBox, QDateEdit, QTabWidget, QListWidget, QListWidgetItem,
    QSplitter, QToolButton, QMenu, QDialog
)
from PySide6.QtCore import Qt, Signal, QDate
from PySide6.QtGui import QFont, QIcon, QAction

from models.cv_data import (
    CVData, ContactInfo, ExperienceEntry, EducationEntry, 
    SkillsData, Skill, ProjectEntry
)

logger = logging.getLogger(__name__)

class ManualEditorWidget(QWidget):
    """Comprehensive manual CV editing interface"""
    
    # Signals
    cv_data_changed = Signal(object)
    section_focus_requested = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.cv_data = CVData()
        self.current_section = "contact"
        
        self.setup_ui()
        self.connect_signals()
        
        logger.info("Manual editor widget initialized")
    
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Create tab widget for different sections
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabPosition(QTabWidget.North)
        
        # Create tabs
        self.create_contact_tab()
        self.create_summary_tab()
        self.create_experience_tab()
        self.create_education_tab()
        self.create_skills_tab()
        self.create_projects_tab()
        
        layout.addWidget(self.tab_widget)
        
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
            QTabBar::tab:hover {
                background-color: #e9ecef;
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
            QLineEdit, QTextEdit, QComboBox, QSpinBox, QDateEdit {
                border: 1px solid #ced4da;
                border-radius: 4px;
                padding: 6px 8px;
                font-size: 12px;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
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
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
            QPushButton.secondary {
                background-color: #6c757d;
            }
            QPushButton.secondary:hover {
                background-color: #545b62;
            }
            QPushButton.danger {
                background-color: #dc3545;
            }
            QPushButton.danger:hover {
                background-color: #c82333;
            }
            QPushButton.success {
                background-color: #28a745;
            }
            QPushButton.success:hover {
                background-color: #218838;
            }
        """)
    
    def create_contact_tab(self):
        """Create contact information tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        
        # Basic Information
        basic_group = QGroupBox("Basic Information")
        basic_layout = QFormLayout(basic_group)
        
        self.full_name_edit = QLineEdit()
        self.full_name_edit.setPlaceholderText("Enter your full name")
        basic_layout.addRow("Full Name *:", self.full_name_edit)
        
        self.professional_title_edit = QLineEdit()
        self.professional_title_edit.setPlaceholderText("e.g., Senior Software Engineer")
        basic_layout.addRow("Professional Title:", self.professional_title_edit)
        
        scroll_layout.addWidget(basic_group)
        
        # Contact Information
        contact_group = QGroupBox("Contact Information")
        contact_layout = QFormLayout(contact_group)
        
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("your.email@example.com")
        contact_layout.addRow("Email *:", self.email_edit)
        
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("+1 (555) 123-4567")
        contact_layout.addRow("Phone:", self.phone_edit)
        
        self.address_edit = QLineEdit()
        self.address_edit.setPlaceholderText("City, State, Country")
        contact_layout.addRow("Address:", self.address_edit)
        
        scroll_layout.addWidget(contact_group)
        
        # Online Presence
        online_group = QGroupBox("Online Presence")
        online_layout = QFormLayout(online_group)
        
        self.linkedin_edit = QLineEdit()
        self.linkedin_edit.setPlaceholderText("https://linkedin.com/in/yourprofile")
        online_layout.addRow("LinkedIn:", self.linkedin_edit)
        
        self.website_edit = QLineEdit()
        self.website_edit.setPlaceholderText("https://yourwebsite.com")
        online_layout.addRow("Website:", self.website_edit)
        
        self.github_edit = QLineEdit()
        self.github_edit.setPlaceholderText("https://github.com/yourusername")
        online_layout.addRow("GitHub:", self.github_edit)
        
        scroll_layout.addWidget(online_group)
        
        scroll_layout.addStretch()
        scroll.setWidget(scroll_widget)
        layout.addWidget(scroll)
        
        self.tab_widget.addTab(widget, "👤 Contact")
    
    def create_summary_tab(self):
        """Create professional summary tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title_label = QLabel("Professional Summary")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        layout.addWidget(title_label)
        
        # Instructions
        instructions = QLabel(
            "Write a compelling professional summary that highlights your key qualifications, "
            "experience, and career objectives. Keep it concise but impactful (2-4 sentences)."
        )
        instructions.setWordWrap(True)
        instructions.setStyleSheet("color: #6c757d; font-style: italic; margin-bottom: 10px;")
        layout.addWidget(instructions)
        
        # Summary text edit
        self.summary_edit = QTextEdit()
        self.summary_edit.setPlaceholderText(
            "Example:\n\n"
            "Experienced software engineer with 5+ years of expertise in full-stack development "
            "and cloud architecture. Proven track record of leading cross-functional teams to "
            "deliver scalable web applications serving millions of users. Passionate about "
            "emerging technologies and committed to writing clean, maintainable code."
        )
        self.summary_edit.setMaximumHeight(200)
        layout.addWidget(self.summary_edit)
        
        # Word count
        self.summary_word_count = QLabel("0 words")
        self.summary_word_count.setStyleSheet("color: #6c757d; font-size: 11px;")
        layout.addWidget(self.summary_word_count)
        
        # AI suggestions (placeholder for future enhancement)
        suggestions_group = QGroupBox("AI Suggestions")
        suggestions_layout = QVBoxLayout(suggestions_group)
        
        suggestions_label = QLabel("AI-powered suggestions will appear here based on your experience and target role.")
        suggestions_label.setStyleSheet("color: #6c757d; font-style: italic;")
        suggestions_layout.addWidget(suggestions_label)
        
        layout.addWidget(suggestions_group)
        layout.addStretch()
        
        self.tab_widget.addTab(widget, "📝 Summary")
    
    def create_experience_tab(self):
        """Create work experience tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Work Experience")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Add experience button
        add_exp_btn = QPushButton("+ Add Experience")
        add_exp_btn.setProperty("class", "success")
        add_exp_btn.clicked.connect(self.add_experience_entry)
        header_layout.addWidget(add_exp_btn)
        
        layout.addLayout(header_layout)
        
        # Scroll area for experiences
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.experience_container = QWidget()
        self.experience_layout = QVBoxLayout(self.experience_container)
        self.experience_layout.setSpacing(10)
        
        # List to store experience widgets
        self.experience_widgets = []
        
        # Add stretch to push entries to top
        self.experience_layout.addStretch()
        
        scroll.setWidget(self.experience_container)
        layout.addWidget(scroll)
        
        self.tab_widget.addTab(widget, "💼 Experience")
    
    def create_education_tab(self):
        """Create education tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Education")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Add education button
        add_edu_btn = QPushButton("+ Add Education")
        add_edu_btn.setProperty("class", "success")
        add_edu_btn.clicked.connect(self.add_education_entry)
        header_layout.addWidget(add_edu_btn)
        
        layout.addLayout(header_layout)
        
        # Scroll area for education
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.education_container = QWidget()
        self.education_layout = QVBoxLayout(self.education_container)
        self.education_layout.setSpacing(10)
        
        # List to store education widgets
        self.education_widgets = []
        
        # Add stretch to push entries to top
        self.education_layout.addStretch()
        
        scroll.setWidget(self.education_container)
        layout.addWidget(scroll)
        
        self.tab_widget.addTab(widget, "🎓 Education")
    
    def create_skills_tab(self):
        """Create skills tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Create splitter for skills categories
        splitter = QSplitter(Qt.Horizontal)
        
        # Technical Skills
        tech_widget = self.create_skills_category_widget(
            "Technical Skills",
            "Programming languages, frameworks, tools, etc.",
            "technical"
        )
        splitter.addWidget(tech_widget)
        
        # Soft Skills
        soft_widget = self.create_skills_category_widget(
            "Soft Skills", 
            "Communication, leadership, problem-solving, etc.",
            "soft"
        )
        splitter.addWidget(soft_widget)
        
        # Languages
        lang_widget = self.create_skills_category_widget(
            "Languages",
            "Spoken languages and proficiency levels",
            "languages"
        )
        splitter.addWidget(lang_widget)
        
        splitter.setSizes([400, 400, 400])
        layout.addWidget(splitter)
        
        self.tab_widget.addTab(widget, "⚡ Skills")
    
    def create_projects_tab(self):
        """Create projects tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Projects")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Add project button
        add_proj_btn = QPushButton("+ Add Project")
        add_proj_btn.setProperty("class", "success")
        add_proj_btn.clicked.connect(self.add_project_entry)
        header_layout.addWidget(add_proj_btn)
        
        layout.addLayout(header_layout)
        
        # Scroll area for projects
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.projects_container = QWidget()
        self.projects_layout = QVBoxLayout(self.projects_container)
        self.projects_layout.setSpacing(10)
        
        # List to store project widgets
        self.project_widgets = []
        
        # Add stretch to push entries to top
        self.projects_layout.addStretch()
        
        scroll.setWidget(self.projects_container)
        layout.addWidget(scroll)
        
        self.tab_widget.addTab(widget, "🚀 Projects")
    
    def create_skills_category_widget(self, title: str, description: str, category: str) -> QWidget:
        """Create skills category widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel(title)
        title_font = QFont()
        title_font.setPointSize(12)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Add skill button
        add_btn = QPushButton("+ Add")
        add_btn.setProperty("class", "success")
        add_btn.clicked.connect(lambda: self.add_skill_entry(category))
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # Description
        desc_label = QLabel(description)
        desc_label.setStyleSheet("color: #6c757d; font-size: 11px; font-style: italic;")
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        # Skills list
        skills_list = QListWidget()
        skills_list.setProperty("category", category)
        setattr(self, f"{category}_skills_list", skills_list)
        layout.addWidget(skills_list)
        
        return widget
    
    def connect_signals(self):
        """Connect widget signals"""
        # Contact fields
        self.full_name_edit.textChanged.connect(self.on_data_changed)
        self.professional_title_edit.textChanged.connect(self.on_data_changed)
        self.email_edit.textChanged.connect(self.on_data_changed)
        self.phone_edit.textChanged.connect(self.on_data_changed)
        self.address_edit.textChanged.connect(self.on_data_changed)
        self.linkedin_edit.textChanged.connect(self.on_data_changed)
        self.website_edit.textChanged.connect(self.on_data_changed)
        self.github_edit.textChanged.connect(self.on_data_changed)
        
        # Summary
        self.summary_edit.textChanged.connect(self.on_summary_changed)
        
        # Tab change
        self.tab_widget.currentChanged.connect(self.on_tab_changed)
    
    def set_cv_data(self, cv_data: CVData):
        """Set CV data and populate fields"""
        self.cv_data = cv_data
        self.populate_fields()
    
    def populate_fields(self):
        """Populate form fields with CV data"""
        if not self.cv_data:
            return
        
        # Contact information
        contact = self.cv_data.contact_info
        self.full_name_edit.setText(contact.full_name)
        self.professional_title_edit.setText(contact.professional_title)
        self.email_edit.setText(contact.email)
        self.phone_edit.setText(contact.phone)
        self.address_edit.setText(contact.address)
        self.linkedin_edit.setText(contact.linkedin_url)
        self.website_edit.setText(contact.website_url)
        self.github_edit.setText(contact.github_url)
        
        # Professional summary
        self.summary_edit.setPlainText(self.cv_data.professional_summary)
        self.update_summary_word_count()
        
        # Experience entries
        self.clear_experience_entries()
        for exp in self.cv_data.experience_entries:
            self.add_experience_entry(exp)
        
        # Education entries
        self.clear_education_entries()
        for edu in self.cv_data.education_entries:
            self.add_education_entry(edu)
        
        # Skills
        self.populate_skills()
        
        # Projects
        self.clear_project_entries()
        for proj in self.cv_data.project_entries:
            self.add_project_entry(proj)
    
    def populate_skills(self):
        """Populate skills lists"""
        if not self.cv_data.skills_data:
            return
        
        # Clear existing items
        self.technical_skills_list.clear()
        self.soft_skills_list.clear()
        self.languages_skills_list.clear()
        
        # Populate technical skills
        for skill in self.cv_data.skills_data.technical_skills:
            self.add_skill_to_list(skill, "technical")
        
        # Populate soft skills
        for skill in self.cv_data.skills_data.soft_skills:
            self.add_skill_to_list(skill, "soft")
        
        # Populate languages
        for skill in self.cv_data.skills_data.languages:
            self.add_skill_to_list(skill, "languages")
    
    def add_skill_to_list(self, skill: Skill, category: str):
        """Add skill to appropriate list"""
        list_widget = getattr(self, f"{category}_skills_list")
        
        item = QListWidgetItem()
        skill_widget = SkillItemWidget(skill, category, self.remove_skill_entry)
        item.setSizeHint(skill_widget.sizeHint())
        
        list_widget.addItem(item)
        list_widget.setItemWidget(item, skill_widget)
    
    def set_active_section(self, section_name: str):
        """Set active editing section"""
        section_map = {
            "contact": 0,
            "summary": 1,
            "experience": 2,
            "education": 3,
            "skills": 4,
            "projects": 5
        }
        
        tab_index = section_map.get(section_name, 0)
        self.tab_widget.setCurrentIndex(tab_index)
        self.current_section = section_name
    
    def on_tab_changed(self, index):
        """Handle tab change"""
        section_names = ["contact", "summary", "experience", "education", "skills", "projects"]
        if 0 <= index < len(section_names):
            self.current_section = section_names[index]
            self.section_focus_requested.emit(self.current_section)
    
    def on_data_changed(self):
        """Handle form data changes"""
        self.update_cv_data()
        self.cv_data_changed.emit(self.cv_data)
    
    def on_summary_changed(self):
        """Handle summary text changes"""
        self.update_summary_word_count()
        self.on_data_changed()
    
    def update_summary_word_count(self):
        """Update summary word count"""
        text = self.summary_edit.toPlainText()
        word_count = len(text.split()) if text.strip() else 0
        self.summary_word_count.setText(f"{word_count} words")
    
    def update_cv_data(self):
        """Update CV data from form fields"""
        if not self.cv_data:
            return
        
        # Update contact info
        self.cv_data.contact_info.full_name = self.full_name_edit.text()
        self.cv_data.contact_info.professional_title = self.professional_title_edit.text()
        self.cv_data.contact_info.email = self.email_edit.text()
        self.cv_data.contact_info.phone = self.phone_edit.text()
        self.cv_data.contact_info.address = self.address_edit.text()
        self.cv_data.contact_info.linkedin_url = self.linkedin_edit.text()
        self.cv_data.contact_info.website_url = self.website_edit.text()
        self.cv_data.contact_info.github_url = self.github_edit.text()
        
        # Update professional summary
        self.cv_data.professional_summary = self.summary_edit.toPlainText()
        
        # Update modification time
        self.cv_data.update_modification_time()
    
    def add_experience_entry(self, experience_data=None):
        """Add new experience entry"""
        if experience_data is None:
            experience_data = ExperienceEntry()
        
        widget = ExperienceEntryWidget(experience_data, self.remove_experience_entry)
        widget.data_changed.connect(self.on_experience_changed)
        
        self.experience_widgets.append(widget)
        
        # Insert before stretch
        self.experience_layout.insertWidget(self.experience_layout.count() - 1, widget)
    
    def add_education_entry(self, education_data=None):
        """Add new education entry"""
        if education_data is None:
            education_data = EducationEntry()
        
        widget = EducationEntryWidget(education_data, self.remove_education_entry)
        widget.data_changed.connect(self.on_education_changed)
        
        self.education_widgets.append(widget)
        
        # Insert before stretch
        self.education_layout.insertWidget(self.education_layout.count() - 1, widget)
    
    def add_project_entry(self, project_data=None):
        """Add new project entry"""
        if project_data is None:
            project_data = ProjectEntry()
        
        widget = ProjectEntryWidget(project_data, self.remove_project_entry)
        widget.data_changed.connect(self.on_project_changed)
        
        self.project_widgets.append(widget)
        
        # Insert before stretch
        self.projects_layout.insertWidget(self.projects_layout.count() - 1, widget)
    
    def add_skill_entry(self, category: str):
        """Add new skill entry"""
        from ui.dialogs.skill_dialog import SkillDialog
        
        dialog = SkillDialog(self, category)
        if dialog.exec() == QDialog.Accepted:
            skill = dialog.get_skill()
            self.add_skill_to_list(skill, category)
            self.on_skills_changed()
    
    def remove_experience_entry(self, widget):
        """Remove experience entry"""
        if widget in self.experience_widgets:
            self.experience_widgets.remove(widget)
            self.experience_layout.removeWidget(widget)
            widget.deleteLater()
            self.on_experience_changed()
    
    def remove_education_entry(self, widget):
        """Remove education entry"""
        if widget in self.education_widgets:
            self.education_widgets.remove(widget)
            self.education_layout.removeWidget(widget)
            widget.deleteLater()
            self.on_education_changed()
    
    def remove_project_entry(self, widget):
        """Remove project entry"""
        if widget in self.project_widgets:
            self.project_widgets.remove(widget)
            self.projects_layout.removeWidget(widget)
            widget.deleteLater()
            self.on_project_changed()
    
    def remove_skill_entry(self, skill_widget, category: str):
        """Remove skill entry"""
        list_widget = getattr(self, f"{category}_skills_list")
        
        for i in range(list_widget.count()):
            item = list_widget.item(i)
            widget = list_widget.itemWidget(item)
            if widget == skill_widget:
                list_widget.takeItem(i)
                break
        
        self.on_skills_changed()
    
    def clear_experience_entries(self):
        """Clear all experience entries"""
        for widget in self.experience_widgets:
            self.experience_layout.removeWidget(widget)
            widget.deleteLater()
        self.experience_widgets.clear()
    
    def clear_education_entries(self):
        """Clear all education entries"""
        for widget in self.education_widgets:
            self.education_layout.removeWidget(widget)
            widget.deleteLater()
        self.education_widgets.clear()
    
    def clear_project_entries(self):
        """Clear all project entries"""
        for widget in self.project_widgets:
            self.projects_layout.removeWidget(widget)
            widget.deleteLater()
        self.project_widgets.clear()
    
    def on_experience_changed(self):
        """Handle experience data changes"""
        experiences = []
        for widget in self.experience_widgets:
            experiences.append(widget.get_experience_data())
        
        self.cv_data.experience_entries = experiences
        self.cv_data.update_modification_time()
        self.cv_data_changed.emit(self.cv_data)
    
    def on_education_changed(self):
        """Handle education data changes"""
        education_entries = []
        for widget in self.education_widgets:
            education_entries.append(widget.get_education_data())
        
        self.cv_data.education_entries = education_entries
        self.cv_data.update_modification_time()
        self.cv_data_changed.emit(self.cv_data)
    
    def on_project_changed(self):
        """Handle project data changes"""
        projects = []
        for widget in self.project_widgets:
            projects.append(widget.get_project_data())
        
        self.cv_data.project_entries = projects
        self.cv_data.update_modification_time()
        self.cv_data_changed.emit(self.cv_data)
    
    def on_skills_changed(self):
        """Handle skills data changes"""
        # Collect skills from all categories
        technical_skills = []
        soft_skills = []
        languages = []
        
        # Get technical skills
        for i in range(self.technical_skills_list.count()):
            item = self.technical_skills_list.item(i)
            widget = self.technical_skills_list.itemWidget(item)
            if hasattr(widget, 'get_skill'):
                technical_skills.append(widget.get_skill())
        
        # Get soft skills
        for i in range(self.soft_skills_list.count()):
            item = self.soft_skills_list.item(i)
            widget = self.soft_skills_list.itemWidget(item)
            if hasattr(widget, 'get_skill'):
                soft_skills.append(widget.get_skill())
        
        # Get languages
        for i in range(self.languages_skills_list.count()):
            item = self.languages_skills_list.item(i)
            widget = self.languages_skills_list.itemWidget(item)
            if hasattr(widget, 'get_skill'):
                languages.append(widget.get_skill())
        
        # Update CV data
        self.cv_data.skills_data.technical_skills = technical_skills
        self.cv_data.skills_data.soft_skills = soft_skills
        self.cv_data.skills_data.languages = languages
        
        self.cv_data.update_modification_time()
        self.cv_data_changed.emit(self.cv_data)
    
    def clear_all(self):
        """Clear all form data"""
        self.cv_data = CVData()
        self.populate_fields()

class ExperienceEntryWidget(QFrame):
    """Widget for editing single experience entry"""
    
    data_changed = Signal()
    
    def __init__(self, experience_data: ExperienceEntry, remove_callback):
        super().__init__()
        self.experience_data = experience_data
        self.remove_callback = remove_callback
        
        self.setup_ui()
        self.populate_fields()
        self.connect_signals()
    
    def setup_ui(self):
        """Setup UI for experience entry"""
        self.setFrameStyle(QFrame.Box)
        self.setStyleSheet("QFrame { border: 1px solid #dee2e6; border-radius: 4px; margin: 5px; }")
        
        layout = QVBoxLayout(self)
        
        # Header with remove button
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Work Experience")
        title_label.setStyleSheet("font-weight: bold; color: #495057;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        remove_btn = QPushButton("Remove")
        remove_btn.setProperty("class", "danger")
        remove_btn.clicked.connect(lambda: self.remove_callback(self))
        header_layout.addWidget(remove_btn)
        
        layout.addLayout(header_layout)
        
        # Form fields
        form_layout = QFormLayout()
        
        self.job_title_edit = QLineEdit()
        self.job_title_edit.setPlaceholderText("e.g., Senior Software Engineer")
        form_layout.addRow("Job Title:", self.job_title_edit)
        
        self.company_edit = QLineEdit()
        self.company_edit.setPlaceholderText("e.g., Google Inc.")
        form_layout.addRow("Company:", self.company_edit)
        
        self.location_edit = QLineEdit()
        self.location_edit.setPlaceholderText("e.g., San Francisco, CA")
        form_layout.addRow("Location:", self.location_edit)
        
        # Date range
        date_layout = QHBoxLayout()
        self.start_date_edit = QLineEdit()
        self.start_date_edit.setPlaceholderText("Jan 2020")
        date_layout.addWidget(self.start_date_edit)
        
        date_layout.addWidget(QLabel("to"))
        
        self.end_date_edit = QLineEdit()
        self.end_date_edit.setPlaceholderText("Dec 2023")
        date_layout.addWidget(self.end_date_edit)
        
        self.current_job_check = QCheckBox("Current Position")
        date_layout.addWidget(self.current_job_check)
        
        form_layout.addRow("Duration:", date_layout)
        
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText("Brief description of your role and key responsibilities...")
        self.description_edit.setMaximumHeight(80)
        form_layout.addRow("Description:", self.description_edit)
        
        self.responsibilities_edit = QTextEdit()
        self.responsibilities_edit.setPlaceholderText("• Achievement or responsibility\n• Another key accomplishment\n• Quantify results when possible")
        self.responsibilities_edit.setMaximumHeight(120)
        form_layout.addRow("Key Achievements:", self.responsibilities_edit)
        
        self.technologies_edit = QLineEdit()
        self.technologies_edit.setPlaceholderText("Python, JavaScript, AWS, Docker (comma-separated)")
        form_layout.addRow("Technologies:", self.technologies_edit)
        
        layout.addLayout(form_layout)
    
    def populate_fields(self):
        """Populate fields with experience data"""
        self.job_title_edit.setText(self.experience_data.job_title)
        self.company_edit.setText(self.experience_data.company_name)
        self.location_edit.setText(self.experience_data.location)
        self.start_date_edit.setText(self.experience_data.start_date)
        self.end_date_edit.setText(self.experience_data.end_date)
        self.current_job_check.setChecked(self.experience_data.is_current)
        self.description_edit.setPlainText(self.experience_data.description)
        
        if self.experience_data.responsibilities:
            self.responsibilities_edit.setPlainText('\n'.join(self.experience_data.responsibilities))
        
        if self.experience_data.technologies:
            self.technologies_edit.setText(', '.join(self.experience_data.technologies))
    
    def connect_signals(self):
        """Connect field signals"""
        self.job_title_edit.textChanged.connect(self.on_data_changed)
        self.company_edit.textChanged.connect(self.on_data_changed)
        self.location_edit.textChanged.connect(self.on_data_changed)
        self.start_date_edit.textChanged.connect(self.on_data_changed)
        self.end_date_edit.textChanged.connect(self.on_data_changed)
        self.current_job_check.toggled.connect(self.on_current_job_changed)
        self.description_edit.textChanged.connect(self.on_data_changed)
        self.responsibilities_edit.textChanged.connect(self.on_data_changed)
        self.technologies_edit.textChanged.connect(self.on_data_changed)
    
    def on_current_job_changed(self, checked):
        """Handle current job checkbox change"""
        self.end_date_edit.setEnabled(not checked)
        if checked:
            self.end_date_edit.clear()
        self.on_data_changed()
    
    def on_data_changed(self):
        """Handle data changes"""
        self.update_experience_data()
        self.data_changed.emit()
    
    def update_experience_data(self):
        """Update experience data from fields"""
        self.experience_data.job_title = self.job_title_edit.text()
        self.experience_data.company_name = self.company_edit.text()
        self.experience_data.location = self.location_edit.text()
        self.experience_data.start_date = self.start_date_edit.text()
        self.experience_data.end_date = self.end_date_edit.text()
        self.experience_data.is_current = self.current_job_check.isChecked()
        self.experience_data.description = self.description_edit.toPlainText()
        
        # Parse responsibilities
        resp_text = self.responsibilities_edit.toPlainText()
        if resp_text.strip():
            self.experience_data.responsibilities = [
                line.strip().lstrip('•').strip() 
                for line in resp_text.split('\n') 
                if line.strip()
            ]
        else:
            self.experience_data.responsibilities = []
        
        # Parse technologies
        tech_text = self.technologies_edit.text()
        if tech_text.strip():
            self.experience_data.technologies = [
                tech.strip() 
                for tech in tech_text.split(',') 
                if tech.strip()
            ]
        else:
            self.experience_data.technologies = []
    
    def get_experience_data(self) -> ExperienceEntry:
        """Get current experience data"""
        self.update_experience_data()
        return self.experience_data

class EducationEntryWidget(QFrame):
    """Widget for editing single education entry"""
    
    data_changed = Signal()
    
    def __init__(self, education_data: EducationEntry, remove_callback):
        super().__init__()
        self.education_data = education_data
        self.remove_callback = remove_callback
        
        self.setup_ui()
        self.populate_fields()
        self.connect_signals()
    
    def setup_ui(self):
        """Setup UI for education entry"""
        self.setFrameStyle(QFrame.Box)
        self.setStyleSheet("QFrame { border: 1px solid #dee2e6; border-radius: 4px; margin: 5px; }")
        
        layout = QVBoxLayout(self)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Education")
        title_label.setStyleSheet("font-weight: bold; color: #495057;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        remove_btn = QPushButton("Remove")
        remove_btn.setProperty("class", "danger")
        remove_btn.clicked.connect(lambda: self.remove_callback(self))
        header_layout.addWidget(remove_btn)
        
        layout.addLayout(header_layout)
        
        # Form fields
        form_layout = QFormLayout()
        
        self.degree_edit = QLineEdit()
        self.degree_edit.setPlaceholderText("e.g., Bachelor of Science")
        form_layout.addRow("Degree:", self.degree_edit)
        
        self.field_edit = QLineEdit()
        self.field_edit.setPlaceholderText("e.g., Computer Science")
        form_layout.addRow("Field of Study:", self.field_edit)
        
        self.institution_edit = QLineEdit()
        self.institution_edit.setPlaceholderText("e.g., Stanford University")
        form_layout.addRow("Institution:", self.institution_edit)
        
        self.location_edit = QLineEdit()
        self.location_edit.setPlaceholderText("e.g., Stanford, CA")
        form_layout.addRow("Location:", self.location_edit)
        
        # Date range
        date_layout = QHBoxLayout()
        self.start_date_edit = QLineEdit()
        self.start_date_edit.setPlaceholderText("Sep 2015")
        date_layout.addWidget(self.start_date_edit)
        
        date_layout.addWidget(QLabel("to"))
        
        self.end_date_edit = QLineEdit()
        self.end_date_edit.setPlaceholderText("Jun 2019")
        date_layout.addWidget(self.end_date_edit)
        
        self.current_study_check = QCheckBox("Currently Studying")
        date_layout.addWidget(self.current_study_check)
        
        form_layout.addRow("Duration:", date_layout)
        
        self.gpa_edit = QLineEdit()
        self.gpa_edit.setPlaceholderText("e.g., 3.8/4.0")
        form_layout.addRow("GPA (optional):", self.gpa_edit)
        
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText("Additional details, honors, thesis topic, etc.")
        self.description_edit.setMaximumHeight(80)
        form_layout.addRow("Description:", self.description_edit)
        
        layout.addLayout(form_layout)
    
    def populate_fields(self):
        """Populate fields with education data"""
        self.degree_edit.setText(self.education_data.degree)
        self.field_edit.setText(self.education_data.field_of_study)
        self.institution_edit.setText(self.education_data.institution)
        self.location_edit.setText(self.education_data.location)
        self.start_date_edit.setText(self.education_data.start_date)
        self.end_date_edit.setText(self.education_data.end_date)
        self.current_study_check.setChecked(self.education_data.is_current)
        self.gpa_edit.setText(self.education_data.gpa)
        self.description_edit.setPlainText(self.education_data.description)
    
    def connect_signals(self):
        """Connect field signals"""
        self.degree_edit.textChanged.connect(self.on_data_changed)
        self.field_edit.textChanged.connect(self.on_data_changed)
        self.institution_edit.textChanged.connect(self.on_data_changed)
        self.location_edit.textChanged.connect(self.on_data_changed)
        self.start_date_edit.textChanged.connect(self.on_data_changed)
        self.end_date_edit.textChanged.connect(self.on_data_changed)
        self.current_study_check.toggled.connect(self.on_current_study_changed)
        self.gpa_edit.textChanged.connect(self.on_data_changed)
        self.description_edit.textChanged.connect(self.on_data_changed)
    
    def on_current_study_changed(self, checked):
        """Handle current study checkbox change"""
        self.end_date_edit.setEnabled(not checked)
        if checked:
            self.end_date_edit.clear()
        self.on_data_changed()
    
    def on_data_changed(self):
        """Handle data changes"""
        self.update_education_data()
        self.data_changed.emit()
    
    def update_education_data(self):
        """Update education data from fields"""
        self.education_data.degree = self.degree_edit.text()
        self.education_data.field_of_study = self.field_edit.text()
        self.education_data.institution = self.institution_edit.text()
        self.education_data.location = self.location_edit.text()
        self.education_data.start_date = self.start_date_edit.text()
        self.education_data.end_date = self.end_date_edit.text()
        self.education_data.is_current = self.current_study_check.isChecked()
        self.education_data.gpa = self.gpa_edit.text()
        self.education_data.description = self.description_edit.toPlainText()
    
    def get_education_data(self) -> EducationEntry:
        """Get current education data"""
        self.update_education_data()
        return self.education_data

class ProjectEntryWidget(QFrame):
    """Widget for editing single project entry"""
    
    data_changed = Signal()
    
    def __init__(self, project_data: ProjectEntry, remove_callback):
        super().__init__()
        self.project_data = project_data
        self.remove_callback = remove_callback
        
        self.setup_ui()
        self.populate_fields()
        self.connect_signals()
    
    def setup_ui(self):
        """Setup UI for project entry"""
        self.setFrameStyle(QFrame.Box)
        self.setStyleSheet("QFrame { border: 1px solid #dee2e6; border-radius: 4px; margin: 5px; }")
        
        layout = QVBoxLayout(self)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Project")
        title_label.setStyleSheet("font-weight: bold; color: #495057;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        remove_btn = QPushButton("Remove")
        remove_btn.setProperty("class", "danger")
        remove_btn.clicked.connect(lambda: self.remove_callback(self))
        header_layout.addWidget(remove_btn)
        
        layout.addLayout(header_layout)
        
        # Form fields
        form_layout = QFormLayout()
        
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("e.g., E-commerce Web Application")
        form_layout.addRow("Project Name:", self.name_edit)
        
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText("Brief description of the project, your role, and key features...")
        self.description_edit.setMaximumHeight(100)
        form_layout.addRow("Description:", self.description_edit)
        
        self.technologies_edit = QLineEdit()
        self.technologies_edit.setPlaceholderText("React, Node.js, MongoDB, AWS (comma-separated)")
        form_layout.addRow("Technologies:", self.technologies_edit)
        
        self.url_edit = QLineEdit()
        self.url_edit.setPlaceholderText("https://project-demo.com")
        form_layout.addRow("Live URL:", self.url_edit)
        
        self.github_edit = QLineEdit()
        self.github_edit.setPlaceholderText("https://github.com/username/project")
        form_layout.addRow("GitHub URL:", self.github_edit)
        
        # Date range
        date_layout = QHBoxLayout()
        self.start_date_edit = QLineEdit()
        self.start_date_edit.setPlaceholderText("Jan 2023")
        date_layout.addWidget(self.start_date_edit)
        
        date_layout.addWidget(QLabel("to"))
        
        self.end_date_edit = QLineEdit()
        self.end_date_edit.setPlaceholderText("Mar 2023")
        date_layout.addWidget(self.end_date_edit)
        
        form_layout.addRow("Duration:", date_layout)
        
        layout.addLayout(form_layout)
    
    def populate_fields(self):
        """Populate fields with project data"""
        self.name_edit.setText(self.project_data.name)
        self.description_edit.setPlainText(self.project_data.description)
        self.url_edit.setText(self.project_data.url)
        self.github_edit.setText(self.project_data.github_url)
        self.start_date_edit.setText(self.project_data.start_date)
        self.end_date_edit.setText(self.project_data.end_date)
        
        if self.project_data.technologies:
            self.technologies_edit.setText(', '.join(self.project_data.technologies))
    
    def connect_signals(self):
        """Connect field signals"""
        self.name_edit.textChanged.connect(self.on_data_changed)
        self.description_edit.textChanged.connect(self.on_data_changed)
        self.technologies_edit.textChanged.connect(self.on_data_changed)
        self.url_edit.textChanged.connect(self.on_data_changed)
        self.github_edit.textChanged.connect(self.on_data_changed)
        self.start_date_edit.textChanged.connect(self.on_data_changed)
        self.end_date_edit.textChanged.connect(self.on_data_changed)
    
    def on_data_changed(self):
        """Handle data changes"""
        self.update_project_data()
        self.data_changed.emit()
    
    def update_project_data(self):
        """Update project data from fields"""
        self.project_data.name = self.name_edit.text()
        self.project_data.description = self.description_edit.toPlainText()
        self.project_data.url = self.url_edit.text()
        self.project_data.github_url = self.github_edit.text()
        self.project_data.start_date = self.start_date_edit.text()
        self.project_data.end_date = self.end_date_edit.text()
        
        # Parse technologies
        tech_text = self.technologies_edit.text()
        if tech_text.strip():
            self.project_data.technologies = [
                tech.strip() 
                for tech in tech_text.split(',') 
                if tech.strip()
            ]
        else:
            self.project_data.technologies = []
    
    def get_project_data(self) -> ProjectEntry:
        """Get current project data"""
        self.update_project_data()
        return self.project_data

class SkillItemWidget(QWidget):
    """Widget for displaying and editing individual skill"""
    
    def __init__(self, skill: Skill, category: str, remove_callback):
        super().__init__()
        self.skill = skill
        self.category = category
        self.remove_callback = remove_callback
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup skill item UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # Skill name
        self.name_label = QLabel(self.skill.name)
        self.name_label.setStyleSheet("font-weight: bold;")
        layout.addWidget(self.name_label)
        
        # Skill level
        if self.skill.level:
            level_label = QLabel(f"({self.skill.level})")
            level_label.setStyleSheet("color: #6c757d; font-size: 11px;")
            layout.addWidget(level_label)
        
        layout.addStretch()
        
        # Remove button
        remove_btn = QPushButton("×")
        remove_btn.setFixedSize(20, 20)
        remove_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        remove_btn.clicked.connect(lambda: self.remove_callback(self, self.category))
        layout.addWidget(remove_btn)
    
    def get_skill(self) -> Skill:
        """Get skill data"""
        return self.skill
