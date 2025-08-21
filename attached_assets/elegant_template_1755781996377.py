"""
Elegant CV template with refined styling
"""

import logging
from typing import Dict, Any, List
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QPixmap

from models.cv_data import CVData

logger = logging.getLogger(__name__)

class ElegantTemplate:
    """Elegant professional CV template with refined typography"""
    
    def __init__(self):
        self.name = "elegant"
        self.display_name = "Elegant"
    
    def generate_preview(self, cv_data: CVData, settings: Dict[str, Any]) -> List[QWidget]:
        """Generate preview widgets for elegant template"""
        widgets = []
        
        # Get settings
        font_size = settings.get('font_size', 12)
        accent_color = settings.get('accent_color', '#8e44ad')  # Purple accent
        
        # Contact section
        if cv_data.contact:
            contact_widget = self.create_contact_section(cv_data.contact, font_size, accent_color)
            widgets.append(contact_widget)
        
        # Summary section
        if cv_data.summary:
            summary_widget = self.create_section_widget(
                "Executive Summary", 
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
        """Create elegant contact information section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 10, 20, 30)
        
        # Background styling
        widget.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0 #f8f9fa, stop: 1 #ffffff);
                border-radius: 8px;
                padding: 15px;
            }}
        """)
        
        # Name with elegant styling
        if contact.name:
            name_label = QLabel(contact.name)
            name_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 8}px;
                    font-weight: 300;
                    color: #2c3e50;
                    letter-spacing: 2px;
                    margin-bottom: 8px;
                    font-family: 'Segoe UI Light', 'Helvetica Neue', Arial;
                }}
            """)
            name_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(name_label)
        
        # Title with italic styling
        if contact.title:
            title_label = QLabel(contact.title)
            title_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 3}px;
                    color: {accent_color};
                    margin-bottom: 15px;
                    font-style: italic;
                    font-weight: 400;
                    letter-spacing: 1px;
                }}
            """)
            title_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(title_label)
        
        # Contact details in elegant format
        contact_details = []
        if contact.email:
            contact_details.append(f"✉ {contact.email}")
        if contact.phone:
            contact_details.append(f"☎ {contact.phone}")
        if contact.linkedin:
            contact_details.append(f"💼 {contact.linkedin}")
        if contact.github:
            contact_details.append(f"⚡ {contact.github}")
        
        if contact_details:
            for detail in contact_details:
                contact_label = QLabel(detail)
                contact_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: {font_size}px;
                        color: #34495e;
                        margin: 3px 0;
                        padding: 2px 0;
                    }}
                """)
                contact_label.setAlignment(Qt.AlignCenter)
                layout.addWidget(contact_label)
        
        # Address with location icon
        if contact.address:
            address_label = QLabel(f"📍 {contact.address}")
            address_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size - 1}px;
                    color: #7f8c8d;
                    margin-top: 8px;
                }}
            """)
            address_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(address_label)
        
        # Decorative separator
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet(f"""
            QFrame {{
                color: {accent_color};
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 transparent, stop: 0.5 {accent_color}, stop: 1 transparent);
                height: 2px;
                margin: 15px 50px;
            }}
        """)
        layout.addWidget(separator)
        
        return widget
    
    def create_section_widget(self, title: str, content: str, font_size: int, accent_color: str) -> QWidget:
        """Create an elegant section widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 0, 10, 25)
        
        # Section header with elegant styling
        header_widget = QWidget()
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        # Decorative line before title
        line_before = QFrame()
        line_before.setFrameShape(QFrame.HLine)
        line_before.setFixedWidth(30)
        line_before.setStyleSheet(f"color: {accent_color}; background-color: {accent_color};")
        header_layout.addWidget(line_before)
        
        # Section title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 3}px;
                font-weight: 500;
                color: {accent_color};
                margin: 0 15px;
                letter-spacing: 1px;
                font-family: 'Segoe UI', Arial, sans-serif;
            }}
        """)
        header_layout.addWidget(title_label)
        
        # Decorative line after title
        line_after = QFrame()
        line_after.setFrameShape(QFrame.HLine)
        line_after.setStyleSheet(f"color: {accent_color}; background-color: {accent_color};")
        header_layout.addWidget(line_after)
        
        layout.addWidget(header_widget)
        
        # Content with refined typography
        content_label = QLabel(content)
        content_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size}px;
                color: #2c3e50;
                line-height: 1.6;
                margin: 15px 20px 10px 20px;
                padding: 10px;
                background-color: #fafbfc;
                border-left: 3px solid {accent_color};
                font-family: 'Segoe UI', Arial, sans-serif;
            }}
        """)
        content_label.setWordWrap(True)
        layout.addWidget(content_label)
        
        return widget
    
    def create_experience_section(self, experiences: List[Dict[str, Any]], font_size: int, accent_color: str) -> QWidget:
        """Create elegant experience section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 0, 10, 25)
        
        # Section header
        header_widget = self.create_section_header("Professional Experience", font_size, accent_color)
        layout.addWidget(header_widget)
        
        # Experience timeline
        for i, exp in enumerate(experiences):
            exp_widget = self.create_experience_entry(exp, font_size, accent_color, i == 0)
            layout.addWidget(exp_widget)
        
        return widget
    
    def create_section_header(self, title: str, font_size: int, accent_color: str) -> QWidget:
        """Create elegant section header"""
        header_widget = QWidget()
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        # Decorative line before title
        line_before = QFrame()
        line_before.setFrameShape(QFrame.HLine)
        line_before.setFixedWidth(30)
        line_before.setStyleSheet(f"color: {accent_color}; background-color: {accent_color};")
        header_layout.addWidget(line_before)
        
        # Section title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 3}px;
                font-weight: 500;
                color: {accent_color};
                margin: 0 15px;
                letter-spacing: 1px;
                font-family: 'Segoe UI', Arial, sans-serif;
            }}
        """)
        header_layout.addWidget(title_label)
        
        # Decorative line after title
        line_after = QFrame()
        line_after.setFrameShape(QFrame.HLine)
        line_after.setStyleSheet(f"color: {accent_color}; background-color: {accent_color};")
        header_layout.addWidget(line_after)
        
        return header_widget
    
    def create_experience_entry(self, exp, font_size: int, accent_color: str, is_first: bool = False) -> QWidget:
        """Create elegant experience entry with timeline styling"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 10, 20, 20)
        
        # Entry background
        widget.setStyleSheet(f"""
            QWidget {{
                background-color: #fafbfc;
                border-left: 4px solid {accent_color};
                border-radius: 6px;
                margin: 5px 0;
            }}
        """)
        
        # Job title and company header
        title_layout = QHBoxLayout()
        
        # Job title and company
        job_info = exp.title if exp.title else ''
        if exp.company:
            job_info += f" • {exp.company}"
        
        job_label = QLabel(job_info)
        job_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 2}px;
                font-weight: 600;
                color: #2c3e50;
                margin-bottom: 5px;
            }}
        """)
        title_layout.addWidget(job_label)
        
        title_layout.addStretch()
        
        # Dates with elegant styling
        if exp.dates:
            dates_label = QLabel(exp.dates)
            dates_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: {accent_color};
                    font-weight: 500;
                    background-color: {accent_color}20;
                    padding: 4px 12px;
                    border-radius: 12px;
                }}
            """)
            title_layout.addWidget(dates_label)
        
        layout.addLayout(title_layout)
        
        # Responsibilities with elegant bullets
        if exp.responsibilities:
            for resp in exp.responsibilities:
                resp_label = QLabel(f"▸ {resp}")
                resp_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: {font_size}px;
                        color: #34495e;
                        margin: 4px 0 4px 15px;
                        line-height: 1.5;
                    }}
                """)
                resp_label.setWordWrap(True)
                layout.addWidget(resp_label)
        
        return widget
    
    def create_education_section(self, education: List[Dict[str, Any]], font_size: int, accent_color: str) -> QWidget:
        """Create elegant education section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 0, 10, 25)
        
        # Section header
        header_widget = self.create_section_header("Academic Background", font_size, accent_color)
        layout.addWidget(header_widget)
        
        # Education entries
        for edu in education:
            edu_widget = self.create_education_entry(edu, font_size, accent_color)
            layout.addWidget(edu_widget)
        
        return widget
    
    def create_education_entry(self, edu, font_size: int, accent_color: str) -> QWidget:
        """Create elegant education entry"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 10, 20, 15)
        
        # Entry styling
        widget.setStyleSheet(f"""
            QWidget {{
                background-color: #f8f9fa;
                border-left: 3px solid {accent_color};
                border-radius: 4px;
                margin: 5px 0;
            }}
        """)
        
        # Degree and institution header
        title_layout = QHBoxLayout()
        
        degree_info = edu.degree if edu.degree else ''
        if edu.institution:
            degree_info += f" • {edu.institution}"
        
        degree_label = QLabel(degree_info)
        degree_label.setStyleSheet(f"""
            QLabel {{
                font-size: {font_size + 1}px;
                font-weight: 600;
                color: #2c3e50;
            }}
        """)
        title_layout.addWidget(degree_label)
        
        title_layout.addStretch()
        
        if edu.dates:
            dates_label = QLabel(edu.dates)
            dates_label.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: {accent_color};
                    font-weight: 500;
                    font-style: italic;
                }}
            """)
            title_layout.addWidget(dates_label)
        
        layout.addLayout(title_layout)
        
        # Details
        if edu.details:
            for detail in edu['details']:
                detail_label = QLabel(f"▸ {detail}")
                detail_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: {font_size}px;
                        color: #34495e;
                        margin: 3px 0 3px 15px;
                    }}
                """)
                detail_label.setWordWrap(True)
                layout.addWidget(detail_label)
        
        return widget
    
    def create_skills_section(self, skills, font_size: int, accent_color: str) -> QWidget:
        """Create elegant skills section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 0, 10, 25)
        
        # Section header
        header_widget = self.create_section_header("Core Competencies", font_size, accent_color)
        layout.addWidget(header_widget)
        
        # Skills container
        skills_container = QWidget()
        skills_layout = QVBoxLayout(skills_container)
        skills_layout.setContentsMargins(20, 15, 20, 15)
        
        skills_container.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0 #fafbfc, stop: 1 #f1f3f4);
                border-radius: 8px;
                border: 1px solid #e9ecef;
            }}
        """)
        
        # Technical skills
        if skills.technical:
            tech_header = QLabel("Technical Expertise")
            tech_header.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 1}px;
                    font-weight: 600;
                    color: {accent_color};
                    margin-bottom: 8px;
                }}
            """)
            skills_layout.addWidget(tech_header)
            
            # Skills as elegant tags
            tech_widget = QWidget()
            tech_layout = QHBoxLayout(tech_widget)
            tech_layout.setContentsMargins(0, 0, 0, 0)
            
            skills_text = ' • '.join(skills.technical)
            tech_content = QLabel(skills_text)
            tech_content.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #2c3e50;
                    margin-left: 10px;
                    margin-bottom: 12px;
                    padding: 8px;
                    background-color: white;
                    border-radius: 4px;
                    border: 1px solid #dee2e6;
                }}
            """)
            tech_content.setWordWrap(True)
            tech_layout.addWidget(tech_content)
            
            skills_layout.addWidget(tech_widget)
        
        # Soft skills
        if skills.soft:
            soft_header = QLabel("Professional Qualities")
            soft_header.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size + 1}px;
                    font-weight: 600;
                    color: {accent_color};
                    margin-bottom: 8px;
                    margin-top: 10px;
                }}
            """)
            skills_layout.addWidget(soft_header)
            
            skills_text = ' • '.join(skills.soft)
            soft_content = QLabel(skills_text)
            soft_content.setStyleSheet(f"""
                QLabel {{
                    font-size: {font_size}px;
                    color: #2c3e50;
                    margin-left: 10px;
                    padding: 8px;
                    background-color: white;
                    border-radius: 4px;
                    border: 1px solid #dee2e6;
                }}
            """)
            soft_content.setWordWrap(True)
            skills_layout.addWidget(soft_content)
        
        layout.addWidget(skills_container)
        
        return widget
