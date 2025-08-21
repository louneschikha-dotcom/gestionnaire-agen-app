"""
Minimal CV template
"""

import logging
from typing import Dict, Any, List
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QPixmap

from models.cv_data import CVData

logger = logging.getLogger(__name__)

class MinimalTemplate:
    """Minimal clean CV template"""
    
    def __init__(self):
        self.name = "minimal"
        self.display_name = "Minimal"
    
    def generate_preview(self, cv_data: CVData, settings: Dict[str, Any]) -> List[QWidget]:
        """Generate preview widgets for minimal template"""
        widgets = []
        
        # Get settings
        font_size = settings.get('font_size', 12)
        accent_color = settings.get('accent_color', '#2c3e50')
        
        # Contact section
        if cv_data.contact:
            contact_widget = self.create_contact_section(cv_data.contact, font_size, accent_color)
            widgets.append(contact_widget)
        
        # Summary section
        if cv_data.summary:
            summary_widget = self.create_section_widget(
                "PROFESSIONAL SUMMARY", 
                cv_data.summary, 
                font_size, 
                accent_color
            )
            widgets.append(summary_widget)
        
        # Experience section
        if cv_data.experience:
            experience_widget = self.create_experience_section(
                cv_data.experience, 
                font_size, 
                accent_color
            )
            widgets.append(experience_widget)
        
        # Education section
        if cv_data.education:
            education_widget = self.create_education_section(
                cv_data.education, 
                font_size, 
                accent_color
            )
            widgets.append(education_widget)
        
        # Skills section
        if cv_data.skills:
            skills_widget = self.create_skills_section(
                cv_data.skills, 
                font_size, 
                accent_color
            )
            widgets.append(skills_widget)
        
        return widgets
    
    def create_contact_section(self, contact, font_size: int, accent_color: str) -> QWidget:
        """Create contact information section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        
        # Name
        if contact.name:
            name_label = QLabel(contact.name)
            name_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 6}px;
                    font-weight: bold;
                    color: {accent_color};
                    margin-bottom: 5px;
                }}
            """)
            name_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(name_label)
        
        # Title
        if contact.title:
            title_label = QLabel(contact.title)
            title_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 2}px;
                    color: #7f8c8d;
                    margin-bottom: 10px;
                    font-style: italic;
                }}
            """)
            title_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(title_label)
        
        # Contact details
        contact_details = []
        if contact.email:
            contact_details.append(contact.email)
        if contact.phone:
            contact_details.append(contact.phone)
        if contact.linkedin:
            contact_details.append(contact.linkedin)
        if contact.github:
            contact_details.append(contact.github)
        
        if contact_details:
            contact_text = ' | '.join(contact_details)
            contact_label = QLabel(contact_text)
            contact_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #34495e;
                    margin-bottom: 5px;
                }}
            """)
            contact_label.setAlignment(Qt.AlignCenter)
            contact_label.setWordWrap(True)
            layout.addWidget(contact_label)
        
        # Address
        if contact.address:
            address_label = QLabel(contact.address)
            address_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #7f8c8d;
                }}
            """)
            address_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(address_label)
        
        # Add separator line
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet(f"color: {accent_color};")
        layout.addWidget(separator)
        
        return widget
    
    def create_section_widget(self, title: str, content: str, font_size: int, accent_color: str) -> QWidget:
        """Create a standard section widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        
        # Section title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 2}px;
                font-weight: bold;
                color: {accent_color};
                border-bottom: 2px solid {accent_color};
                padding-bottom: 5px;
                margin-bottom: 10px;
            }}
        """)
        layout.addWidget(title_label)
        
        # Content
        content_label = QLabel(content)
        content_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size}px;
                color: #34495e;
                line-height: 1.4;
                margin-left: 10px;
            }}
        """)
        content_label.setWordWrap(True)
        layout.addWidget(content_label)
        
        return widget
    
    def create_experience_section(self, experiences: List[Dict[str, Any]], font_size: int, accent_color: str) -> QWidget:
        """Create experience section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        
        # Section title
        title_label = QLabel("PROFESSIONAL EXPERIENCE")
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 2}px;
                font-weight: bold;
                color: {accent_color};
                border-bottom: 2px solid {accent_color};
                padding-bottom: 5px;
                margin-bottom: 15px;
            }}
        """)
        layout.addWidget(title_label)
        
        # Experience entries
        for exp in experiences:
            exp_widget = self.create_experience_entry(exp, font_size)
            layout.addWidget(exp_widget)
        
        return widget
    
    def create_experience_entry(self, exp, font_size: int) -> QWidget:
        """Create single experience entry"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 0, 0, 15)
        
        # Job title, company and dates
        title_layout = QHBoxLayout()
        
        job_info = exp.title if exp.title else ''
        if exp.company:
            job_info += f" at {exp.company}"
        
        job_label = QLabel(job_info)
        job_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 1}px;
                font-weight: bold;
                color: #2c3e50;
            }}
        """)
        title_layout.addWidget(job_label)
        
        title_layout.addStretch()
        
        if exp.dates:
            dates_label = QLabel(exp.dates)
            dates_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #7f8c8d;
                    font-style: italic;
                }}
            """)
            title_layout.addWidget(dates_label)
        
        layout.addLayout(title_layout)
        
        # Responsibilities
        if exp.responsibilities:
            for resp in exp.responsibilities:
                resp_label = QLabel(f"• {resp}")
                resp_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: {font_size}px;
                        color: #34495e;
                        margin-left: 15px;
                        margin-top: 2px;
                    }}
                """)
                resp_label.setWordWrap(True)
                layout.addWidget(resp_label)
        
        return widget
    
    def create_education_section(self, education: List[Dict[str, Any]], font_size: int, accent_color: str) -> QWidget:
        """Create education section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        
        # Section title
        title_label = QLabel("EDUCATION")
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 2}px;
                font-weight: bold;
                color: {accent_color};
                border-bottom: 2px solid {accent_color};
                padding-bottom: 5px;
                margin-bottom: 15px;
            }}
        """)
        layout.addWidget(title_label)
        
        # Education entries
        for edu in education:
            edu_widget = self.create_education_entry(edu, font_size)
            layout.addWidget(edu_widget)
        
        return widget
    
    def create_education_entry(self, edu, font_size: int) -> QWidget:
        """Create single education entry"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 0, 0, 15)
        
        # Degree, institution and dates
        title_layout = QHBoxLayout()
        
        degree_info = edu.get('degree', '')
        if edu.get('institution'):
            degree_info += f" - {edu['institution']}"
        
        degree_label = QLabel(degree_info)
        degree_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 1}px;
                font-weight: bold;
                color: #2c3e50;
            }}
        """)
        title_layout.addWidget(degree_label)
        
        title_layout.addStretch()
        
        if edu.get('dates'):
            dates_label = QLabel(edu['dates'])
            dates_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #7f8c8d;
                    font-style: italic;
                }}
            """)
            title_layout.addWidget(dates_label)
        
        layout.addLayout(title_layout)
        
        # Details
        if edu.get('details'):
            for detail in edu['details']:
                detail_label = QLabel(f"• {detail}")
                detail_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: {font_size}px;
                        color: #34495e;
                        margin-left: 15px;
                        margin-top: 2px;
                    }}
                """)
                detail_label.setWordWrap(True)
                layout.addWidget(detail_label)
        
        return widget
    
    def create_skills_section(self, skills, font_size: int, accent_color: str) -> QWidget:
        """Create skills section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        
        # Section title
        title_label = QLabel("SKILLS")
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 2}px;
                font-weight: bold;
                color: {accent_color};
                border-bottom: 2px solid {accent_color};
                padding-bottom: 5px;
                margin-bottom: 15px;
            }}
        """)
        layout.addWidget(title_label)
        
        # Technical skills
        if skills.technical:
            tech_label = QLabel("Technical Skills:")
            tech_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 1}px;
                    font-weight: bold;
                    color: #2c3e50;
                    margin-left: 10px;
                    margin-bottom: 5px;
                }}
            """)
            layout.addWidget(tech_label)
            
            tech_content = QLabel(', '.join(skills.technical))
            tech_content.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #34495e;
                    margin-left: 20px;
                    margin-bottom: 10px;
                }}
            """)
            tech_content.setWordWrap(True)
            layout.addWidget(tech_content)
        
        # Soft skills
        if skills.soft:
            soft_label = QLabel("Soft Skills:")
            soft_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 1}px;
                    font-weight: bold;
                    color: #2c3e50;
                    margin-left: 10px;
                    margin-bottom: 5px;
                }}
            """)
            layout.addWidget(soft_label)
            
            soft_content = QLabel(', '.join(skills.soft))
            soft_content.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #34495e;
                    margin-left: 20px;
                }}
            """)
            soft_content.setWordWrap(True)
            layout.addWidget(soft_content)
        
        return widget
