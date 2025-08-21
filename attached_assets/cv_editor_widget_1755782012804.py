"""
CV Manual Editor Widget

Provides a comprehensive interface for manual CV editing with form fields
for all CV sections: contact info, summary, experience, education, and skills.
"""

import logging
from typing import List, Dict, Any
from dataclasses import asdict
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QScrollArea,
    QLineEdit, QTextEdit, QPushButton, QLabel, QGroupBox, QFrame,
    QGridLayout, QMessageBox, QSplitter
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

from models.cv_data import CVData, ContactInfo, ExperienceEntry, EducationEntry, SkillsData

logger = logging.getLogger(__name__)

class CVEditorWidget(QWidget):
    """Comprehensive CV editing interface"""
    
    # Signals
    cv_updated = Signal(object)  # Emitted when CV data is modified
    
    def __init__(self):
        super().__init__()
        self.cv_data = None
        self.setup_ui()
        self.setup_connections()
    
    def setup_ui(self):
        """Initialize the user interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Title
        title = QLabel("Manual CV Editor")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Scroll area for editor content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        # Main editor widget
        self.editor_widget = QWidget()
        self.editor_layout = QVBoxLayout(self.editor_widget)
        
        # Create sections
        self.create_contact_section()
        self.create_summary_section()
        self.create_experience_section()
        self.create_education_section()
        self.create_skills_section()
        
        # Apply changes button
        self.apply_button = QPushButton("Apply Changes")
        self.apply_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
        """)
        self.editor_layout.addWidget(self.apply_button)
        
        scroll.setWidget(self.editor_widget)
        layout.addWidget(scroll)
        
        # Initially hide until CV data is loaded
        self.setVisible(False)
    
    def create_contact_section(self):
        """Create contact information editing section"""
        group = QGroupBox("Contact Information")
        layout = QFormLayout(group)
        
        self.contact_fields = {
            'name': QLineEdit(),
            'title': QLineEdit(),
            'email': QLineEdit(),
            'phone': QLineEdit(),
            'address': QLineEdit(),
            'linkedin': QLineEdit(),
            'website': QLineEdit()
        }
        
        layout.addRow("Full Name:", self.contact_fields['name'])
        layout.addRow("Title:", self.contact_fields['title'])
        layout.addRow("Email:", self.contact_fields['email'])
        layout.addRow("Phone:", self.contact_fields['phone'])
        layout.addRow("Address:", self.contact_fields['address'])
        layout.addRow("LinkedIn:", self.contact_fields['linkedin'])
        layout.addRow("Website:", self.contact_fields['website'])
        
        self.editor_layout.addWidget(group)
    
    def create_summary_section(self):
        """Create professional summary editing section"""
        group = QGroupBox("Professional Summary")
        layout = QVBoxLayout(group)
        
        self.summary_field = QTextEdit()
        self.summary_field.setMaximumHeight(120)
        self.summary_field.setPlaceholderText("Enter your professional summary...")
        
        layout.addWidget(self.summary_field)
        self.editor_layout.addWidget(group)
    
    def create_experience_section(self):
        """Create work experience editing section"""
        self.experience_group = QGroupBox("Work Experience")
        self.experience_layout = QVBoxLayout(self.experience_group)
        
        # Add experience button
        add_exp_btn = QPushButton("+ Add Experience")
        add_exp_btn.clicked.connect(self.add_experience_entry)
        add_exp_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        self.experience_layout.addWidget(add_exp_btn)
        
        # Container for experience entries
        self.experience_entries = []
        
        self.editor_layout.addWidget(self.experience_group)
    
    def create_education_section(self):
        """Create education editing section"""
        self.education_group = QGroupBox("Education")
        self.education_layout = QVBoxLayout(self.education_group)
        
        # Add education button
        add_edu_btn = QPushButton("+ Add Education")
        add_edu_btn.clicked.connect(self.add_education_entry)
        add_edu_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        self.education_layout.addWidget(add_edu_btn)
        
        # Container for education entries
        self.education_entries = []
        
        self.editor_layout.addWidget(self.education_group)
    
    def create_skills_section(self):
        """Create skills editing section"""
        group = QGroupBox("Skills")
        layout = QVBoxLayout(group)
        
        # Technical skills
        tech_label = QLabel("Technical Skills:")
        tech_label.setFont(QFont("Arial", 10, QFont.Bold))
        self.technical_skills = QTextEdit()
        self.technical_skills.setMaximumHeight(80)
        self.technical_skills.setPlaceholderText("Enter technical skills separated by commas...")
        
        layout.addWidget(tech_label)
        layout.addWidget(self.technical_skills)
        
        # Soft skills
        soft_label = QLabel("Soft Skills:")
        soft_label.setFont(QFont("Arial", 10, QFont.Bold))
        self.soft_skills = QTextEdit()
        self.soft_skills.setMaximumHeight(80)
        self.soft_skills.setPlaceholderText("Enter soft skills separated by commas...")
        
        layout.addWidget(soft_label)
        layout.addWidget(self.soft_skills)
        
        self.editor_layout.addWidget(group)
    
    def add_experience_entry(self):
        """Add new work experience entry"""
        entry_widget = self.create_experience_entry_widget()
        self.experience_entries.append(entry_widget)
        # Insert before the add button
        self.experience_layout.insertWidget(self.experience_layout.count() - 1, entry_widget)
    
    def add_education_entry(self):
        """Add new education entry"""
        entry_widget = self.create_education_entry_widget()
        self.education_entries.append(entry_widget)
        # Insert before the add button
        self.education_layout.insertWidget(self.education_layout.count() - 1, entry_widget)
    
    def create_experience_entry_widget(self, experience_data=None):
        """Create single experience entry widget"""
        frame = QFrame()
        frame.setFrameStyle(QFrame.Box)
        frame.setStyleSheet("QFrame { border: 1px solid #bdc3c7; border-radius: 4px; margin: 5px; }")
        
        layout = QVBoxLayout(frame)
        
        # Header with remove button
        header_layout = QHBoxLayout()
        title_label = QLabel("Work Experience Entry")
        title_label.setFont(QFont("Arial", 10, QFont.Bold))
        
        remove_btn = QPushButton("Remove")
        remove_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                padding: 4px 8px;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        remove_btn.clicked.connect(lambda: self.remove_experience_entry(frame))
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(remove_btn)
        
        layout.addLayout(header_layout)
        
        # Form fields
        form_layout = QFormLayout()
        
        fields = {
            'title': QLineEdit(),
            'company': QLineEdit(),
            'dates': QLineEdit(),
            'responsibilities': QTextEdit()
        }
        
        fields['responsibilities'].setMaximumHeight(100)
        fields['dates'].setPlaceholderText("e.g., Jan 2020 - Present")
        fields['responsibilities'].setPlaceholderText("Enter responsibilities, one per line...")
        
        form_layout.addRow("Job Title:", fields['title'])
        form_layout.addRow("Company:", fields['company'])
        form_layout.addRow("Dates:", fields['dates'])
        form_layout.addRow("Responsibilities:", fields['responsibilities'])
        
        layout.addLayout(form_layout)
        
        # Store fields in widget for easy access
        frame.fields = fields
        
        # Populate with existing data
        if experience_data:
            fields['title'].setText(experience_data.title or "")
            fields['company'].setText(experience_data.company or "")
            fields['dates'].setText(experience_data.dates or "")
            if experience_data.responsibilities:
                fields['responsibilities'].setText('\n'.join(experience_data.responsibilities))
        
        return frame
    
    def create_education_entry_widget(self, education_data=None):
        """Create single education entry widget"""
        frame = QFrame()
        frame.setFrameStyle(QFrame.Box)
        frame.setStyleSheet("QFrame { border: 1px solid #bdc3c7; border-radius: 4px; margin: 5px; }")
        
        layout = QVBoxLayout(frame)
        
        # Header with remove button
        header_layout = QHBoxLayout()
        title_label = QLabel("Education Entry")
        title_label.setFont(QFont("Arial", 10, QFont.Bold))
        
        remove_btn = QPushButton("Remove")
        remove_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                padding: 4px 8px;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        remove_btn.clicked.connect(lambda: self.remove_education_entry(frame))
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(remove_btn)
        
        layout.addLayout(header_layout)
        
        # Form fields
        form_layout = QFormLayout()
        
        fields = {
            'degree': QLineEdit(),
            'institution': QLineEdit(),
            'dates': QLineEdit(),
            'details': QTextEdit()
        }
        
        fields['details'].setMaximumHeight(80)
        fields['dates'].setPlaceholderText("e.g., 2016-2020")
        fields['details'].setPlaceholderText("Enter additional details, one per line...")
        
        form_layout.addRow("Degree:", fields['degree'])
        form_layout.addRow("Institution:", fields['institution'])
        form_layout.addRow("Dates:", fields['dates'])
        form_layout.addRow("Details:", fields['details'])
        
        layout.addLayout(form_layout)
        
        # Store fields in widget for easy access
        frame.fields = fields
        
        # Populate with existing data
        if education_data:
            fields['degree'].setText(education_data.degree or "")
            fields['institution'].setText(education_data.institution or "")
            fields['dates'].setText(education_data.dates or "")
            if education_data.details:
                fields['details'].setText('\n'.join(education_data.details))
        
        return frame
    
    def remove_experience_entry(self, widget):
        """Remove experience entry"""
        self.experience_entries.remove(widget)
        self.experience_layout.removeWidget(widget)
        widget.deleteLater()
    
    def remove_education_entry(self, widget):
        """Remove education entry"""
        self.education_entries.remove(widget)
        self.education_layout.removeWidget(widget)
        widget.deleteLater()
    
    def setup_connections(self):
        """Setup signal connections"""
        self.apply_button.clicked.connect(self.apply_changes)
    
    def load_cv_data(self, cv_data: CVData):
        """Load CV data into editor"""
        self.cv_data = cv_data
        
        # Populate contact fields
        if cv_data.contact:
            self.contact_fields['name'].setText(cv_data.contact.name or "")
            self.contact_fields['title'].setText(cv_data.contact.title or "")
            self.contact_fields['email'].setText(cv_data.contact.email or "")
            self.contact_fields['phone'].setText(cv_data.contact.phone or "")
            self.contact_fields['address'].setText(cv_data.contact.address or "")
            self.contact_fields['linkedin'].setText(cv_data.contact.linkedin or "")
            self.contact_fields['website'].setText(cv_data.contact.website or "")
        
        # Populate summary
        self.summary_field.setText(cv_data.summary or "")
        
        # Clear existing entries
        self.clear_experience_entries()
        self.clear_education_entries()
        
        # Populate experience
        if cv_data.experience:
            for exp in cv_data.experience:
                entry_widget = self.create_experience_entry_widget(exp)
                self.experience_entries.append(entry_widget)
                self.experience_layout.insertWidget(self.experience_layout.count() - 1, entry_widget)
        
        # Populate education
        if cv_data.education:
            for edu in cv_data.education:
                entry_widget = self.create_education_entry_widget(edu)
                self.education_entries.append(entry_widget)
                self.education_layout.insertWidget(self.education_layout.count() - 1, entry_widget)
        
        # Populate skills
        if cv_data.skills:
            if cv_data.skills.technical:
                self.technical_skills.setText(', '.join(cv_data.skills.technical))
            if cv_data.skills.soft:
                self.soft_skills.setText(', '.join(cv_data.skills.soft))
        
        # Show the editor
        self.setVisible(True)
    
    def clear_experience_entries(self):
        """Clear all experience entries"""
        for entry in self.experience_entries:
            self.experience_layout.removeWidget(entry)
            entry.deleteLater()
        self.experience_entries.clear()
    
    def clear_education_entries(self):
        """Clear all education entries"""
        for entry in self.education_entries:
            self.education_layout.removeWidget(entry)
            entry.deleteLater()
        self.education_entries.clear()
    
    def apply_changes(self):
        """Apply manual changes to CV data"""
        try:
            # Update contact information
            if self.cv_data.contact:
                self.cv_data.contact.name = self.contact_fields['name'].text().strip()
                self.cv_data.contact.title = self.contact_fields['title'].text().strip()
                self.cv_data.contact.email = self.contact_fields['email'].text().strip()
                self.cv_data.contact.phone = self.contact_fields['phone'].text().strip()
                self.cv_data.contact.address = self.contact_fields['address'].text().strip()
                self.cv_data.contact.linkedin = self.contact_fields['linkedin'].text().strip()
                self.cv_data.contact.website = self.contact_fields['website'].text().strip()
            
            # Update summary
            self.cv_data.summary = self.summary_field.toPlainText().strip()
            
            # Update experience
            experience_list = []
            for entry in self.experience_entries:
                fields = entry.fields
                responsibilities = []
                resp_text = fields['responsibilities'].toPlainText().strip()
                if resp_text:
                    responsibilities = [r.strip() for r in resp_text.split('\n') if r.strip()]
                
                exp = ExperienceEntry(
                    title=fields['title'].text().strip(),
                    company=fields['company'].text().strip(),
                    dates=fields['dates'].text().strip(),
                    responsibilities=responsibilities
                )
                if exp.title or exp.company:  # Only add if has some content
                    experience_list.append(exp)
            
            self.cv_data.experience = experience_list
            
            # Update education
            education_list = []
            for entry in self.education_entries:
                fields = entry.fields
                details = []
                details_text = fields['details'].toPlainText().strip()
                if details_text:
                    details = [d.strip() for d in details_text.split('\n') if d.strip()]
                
                edu = EducationEntry(
                    degree=fields['degree'].text().strip(),
                    institution=fields['institution'].text().strip(),
                    dates=fields['dates'].text().strip(),
                    details=details
                )
                if edu.degree or edu.institution:  # Only add if has some content
                    education_list.append(edu)
            
            self.cv_data.education = education_list
            
            # Update skills
            technical_text = self.technical_skills.toPlainText().strip()
            soft_text = self.soft_skills.toPlainText().strip()
            
            technical_list = []
            if technical_text:
                technical_list = [s.strip() for s in technical_text.split(',') if s.strip()]
            
            soft_list = []
            if soft_text:
                soft_list = [s.strip() for s in soft_text.split(',') if s.strip()]
            
            self.cv_data.skills = SkillsData(technical=technical_list, soft=soft_list)
            
            # Emit signal with updated data
            self.cv_updated.emit(self.cv_data)
            
            # Show success message
            QMessageBox.information(self, "Success", "CV changes applied successfully!")
            
            logger.info("CV data manually updated successfully")
            
        except Exception as e:
            logger.error(f"Error applying CV changes: {e}")
            QMessageBox.critical(self, "Error", f"Failed to apply changes:\n{str(e)}")
    
    def clear_editor(self):
        """Clear all editor fields"""
        # Clear contact fields
        for field in self.contact_fields.values():
            field.clear()
        
        # Clear summary
        self.summary_field.clear()
        
        # Clear experience entries
        self.clear_experience_entries()
        
        # Clear education entries
        self.clear_education_entries()
        
        # Clear skills
        self.technical_skills.clear()
        self.soft_skills.clear()
        
        # Hide editor
        self.setVisible(False)
        
        self.cv_data = None