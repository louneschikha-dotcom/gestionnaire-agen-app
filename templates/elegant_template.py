"""
Elegant Template
Professional CV template with sophisticated design elements
"""

import logging
from typing import List, Dict, Any
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from templates.base_template import BaseTemplate
from models.cv_data import CVData

logger = logging.getLogger(__name__)

class ElegantTemplate(BaseTemplate):
    """Elegant CV template with professional styling"""
    
    def __init__(self):
        super().__init__(
            name="elegant",
            description="Professional layout with elegant design elements"
        )
    
    def get_default_settings(self) -> Dict[str, Any]:
        """Get default template settings"""
        return {
            'font_family': 'Georgia',
            'font_size': 11,
            'line_spacing': 1.3,
            'margin_top': 25,
            'margin_bottom': 25,
            'margin_left': 20,
            'margin_right': 20,
            'header_font_size': 18,
            'section_font_size': 14,
            'theme': 'navy',
            'show_contact_icons': True,
            'header_background': True,
            'section_borders': True
        }
    
    def generate_preview_widgets(self, cv_data: CVData, settings: Dict[str, Any] = None) -> List[QWidget]:
        """Generate preview widgets for the template"""
        settings = self.merge_settings(settings)
        widgets = []
        
        # Header with background
        if cv_data.contact_info.has_content():
            header_widget = self.create_header_widget(cv_data, settings)
            widgets.append(header_widget)
        
        # Professional summary
        if cv_data.professional_summary.strip():
            summary_widget = self.create_summary_widget(cv_data, settings)
            widgets.append(summary_widget)
        
        # Experience section
        if cv_data.experience_entries:
            experience_widget = self.create_experience_widget(cv_data, settings)
            widgets.append(experience_widget)
        
        # Education section
        if cv_data.education_entries:
            education_widget = self.create_education_widget(cv_data, settings)
            widgets.append(education_widget)
        
        # Skills section
        if cv_data.skills_data.has_content():
            skills_widget = self.create_skills_widget(cv_data, settings)
            widgets.append(skills_widget)
        
        # Projects section
        if cv_data.project_entries:
            projects_widget = self.create_projects_widget(cv_data, settings)
            widgets.append(projects_widget)
        
        return widgets
    
    def create_header_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create elegant header widget with background"""
        widget = QFrame()
        widget.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
                border-radius: 8px;
                margin-bottom: 20px;
            }
        """)
        
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(25, 20, 25, 20)
        layout.setSpacing(8)
        
        contact = cv_data.contact_info
        
        # Name
        if contact.full_name:
            name_label = QLabel(contact.full_name)
            name_font = QFont(settings['font_family'], settings['header_font_size'])
            name_font.setBold(True)
            name_label.setFont(name_font)
            name_label.setAlignment(Qt.AlignCenter)
            name_label.setStyleSheet("color: white; margin-bottom: 5px; letter-spacing: 2px;")
            layout.addWidget(name_label)
        
        # Professional title
        if contact.professional_title:
            title_label = QLabel(contact.professional_title)
            title_font = QFont(settings['font_family'], settings['font_size'] + 2)
            title_font.setItalic(True)
            title_label.setFont(title_font)
            title_label.setAlignment(Qt.AlignCenter)
            title_label.setStyleSheet("color: #bdc3c7; margin-bottom: 10px;")
            layout.addWidget(title_label)
        
        # Contact information in elegant layout
        contact_widget = QWidget()
        contact_layout = QHBoxLayout(contact_widget)
        contact_layout.setContentsMargins(0, 0, 0, 0)
        contact_layout.setSpacing(20)
        
        # Left side contact info
        left_contact = QWidget()
        left_layout = QVBoxLayout(left_contact)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(3)
        
        if contact.email:
            email_label = QLabel(f"✉ {contact.email}")
            email_label.setStyleSheet("color: #ecf0f1; font-size: 10pt;")
            left_layout.addWidget(email_label)
        
        if contact.phone:
            phone_label = QLabel(f"📞 {contact.phone}")
            phone_label.setStyleSheet("color: #ecf0f1; font-size: 10pt;")
            left_layout.addWidget(phone_label)
        
        # Right side contact info
        right_contact = QWidget()
        right_layout = QVBoxLayout(right_contact)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(3)
        
        if contact.address:
            address_label = QLabel(f"📍 {contact.address}")
            address_label.setStyleSheet("color: #ecf0f1; font-size: 10pt;")
            right_layout.addWidget(address_label)
        
        if contact.linkedin_url:
            linkedin_label = QLabel(f"💼 LinkedIn")
            linkedin_label.setStyleSheet("color: #3498db; font-size: 10pt;")
            right_layout.addWidget(linkedin_label)
        
        contact_layout.addWidget(left_contact)
        contact_layout.addStretch()
        contact_layout.addWidget(right_contact)
        
        layout.addWidget(contact_widget)
        
        return widget
    
    def create_summary_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create elegant summary widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(10)
        
        # Section title with elegant styling
        title_frame = QFrame()
        title_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 #3498db, stop: 1 #2980b9);
                border-radius: 4px;
                margin-bottom: 10px;
            }
        """)
        
        title_layout = QHBoxLayout(title_frame)
        title_layout.setContentsMargins(15, 8, 15, 8)
        
        title_label = QLabel("PROFESSIONAL SUMMARY")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: white; letter-spacing: 1px;")
        title_layout.addWidget(title_label)
        
        layout.addWidget(title_frame)
        
        # Summary content with elegant formatting
        content_frame = QFrame()
        content_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border-left: 4px solid #3498db;
                border-radius: 4px;
                padding: 15px;
            }
        """)
        
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(15, 15, 15, 15)
        
        summary_label = QLabel(cv_data.professional_summary)
        summary_font = QFont(settings['font_family'], settings['font_size'])
        summary_label.setFont(summary_font)
        summary_label.setWordWrap(True)
        summary_label.setStyleSheet("color: #2c3e50; line-height: 1.5; font-style: italic;")
        content_layout.addWidget(summary_label)
        
        layout.addWidget(content_frame)
        
        return widget
    
    def create_experience_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create elegant experience section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(15)
        
        # Section title
        title_frame = self.create_section_title("PROFESSIONAL EXPERIENCE", settings)
        layout.addWidget(title_frame)
        
        # Experience entries
        for i, entry in enumerate(cv_data.experience_entries):
            if not entry.has_content():
                continue
            
            entry_frame = QFrame()
            entry_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {'#ffffff' if i % 2 == 0 else '#f8f9fa'};
                    border: 1px solid #dee2e6;
                    border-radius: 6px;
                    margin-bottom: 10px;
                }}
            """)
            
            entry_layout = QVBoxLayout(entry_frame)
            entry_layout.setContentsMargins(20, 15, 20, 15)
            entry_layout.setSpacing(8)
            
            # Job title and dates header
            header_layout = QHBoxLayout()
            
            if entry.job_title:
                job_label = QLabel(entry.job_title)
                job_font = QFont(settings['font_family'], settings['font_size'] + 2)
                job_font.setBold(True)
                job_label.setFont(job_font)
                job_label.setStyleSheet("color: #2c3e50;")
                header_layout.addWidget(job_label)
            
            header_layout.addStretch()
            
            # Date range with elegant styling
            date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
            if date_range:
                date_frame = QFrame()
                date_frame.setStyleSheet("""
                    QFrame {
                        background-color: #34495e;
                        border-radius: 12px;
                        padding: 4px 12px;
                    }
                """)
                
                date_layout = QHBoxLayout(date_frame)
                date_layout.setContentsMargins(8, 4, 8, 4)
                
                date_label = QLabel(date_range)
                date_font = QFont(settings['font_family'], settings['font_size'] - 1)
                date_font.setBold(True)
                date_label.setFont(date_font)
                date_label.setStyleSheet("color: white;")
                date_layout.addWidget(date_label)
                
                header_layout.addWidget(date_frame)
            
            entry_layout.addLayout(header_layout)
            
            # Company and location
            if entry.company_name:
                company_text = entry.company_name
                if entry.location:
                    company_text += f" • {entry.location}"
                
                company_label = QLabel(company_text)
                company_font = QFont(settings['font_family'], settings['font_size'] + 1)
                company_font.setItalic(True)
                company_label.setFont(company_font)
                company_label.setStyleSheet("color: #7f8c8d; font-weight: 500;")
                entry_layout.addWidget(company_label)
            
            # Description
            if entry.description:
                desc_label = QLabel(entry.description)
                desc_font = QFont(settings['font_family'], settings['font_size'])
                desc_label.setFont(desc_font)
                desc_label.setWordWrap(True)
                desc_label.setStyleSheet("color: #2c3e50; margin-top: 8px; line-height: 1.4;")
                entry_layout.addWidget(desc_label)
            
            # Responsibilities and achievements with elegant bullets
            all_items = entry.responsibilities + entry.achievements
            if all_items:
                for item in all_items:
                    item_widget = QWidget()
                    item_layout = QHBoxLayout(item_widget)
                    item_layout.setContentsMargins(10, 2, 0, 2)
                    item_layout.setSpacing(8)
                    
                    # Elegant bullet
                    bullet_label = QLabel("▶")
                    bullet_label.setStyleSheet("color: #3498db; font-size: 8pt;")
                    item_layout.addWidget(bullet_label)
                    
                    item_label = QLabel(item)
                    item_font = QFont(settings['font_family'], settings['font_size'])
                    item_label.setFont(item_font)
                    item_label.setWordWrap(True)
                    item_label.setStyleSheet("color: #2c3e50;")
                    item_layout.addWidget(item_label)
                    
                    entry_layout.addWidget(item_widget)
            
            layout.addWidget(entry_frame)
        
        return widget
    
    def create_education_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create elegant education section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(12)
        
        # Section title
        title_frame = self.create_section_title("EDUCATION", settings)
        layout.addWidget(title_frame)
        
        # Education entries
        for entry in cv_data.education_entries:
            if not entry.has_content():
                continue
            
            entry_frame = QFrame()
            entry_frame.setStyleSheet("""
                QFrame {
                    background-color: #ffffff;
                    border: 1px solid #dee2e6;
                    border-left: 4px solid #e74c3c;
                    border-radius: 6px;
                    margin-bottom: 8px;
                }
            """)
            
            entry_layout = QVBoxLayout(entry_frame)
            entry_layout.setContentsMargins(20, 12, 20, 12)
            entry_layout.setSpacing(6)
            
            # Degree and dates
            header_layout = QHBoxLayout()
            
            if entry.degree:
                degree_text = entry.degree
                if entry.field_of_study:
                    degree_text += f" in {entry.field_of_study}"
                
                degree_label = QLabel(degree_text)
                degree_font = QFont(settings['font_family'], settings['font_size'] + 1)
                degree_font.setBold(True)
                degree_label.setFont(degree_font)
                degree_label.setStyleSheet("color: #2c3e50;")
                header_layout.addWidget(degree_label)
            
            header_layout.addStretch()
            
            # Date range
            date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
            if date_range:
                date_label = QLabel(date_range)
                date_font = QFont(settings['font_family'], settings['font_size'])
                date_font.setBold(True)
                date_label.setFont(date_font)
                date_label.setStyleSheet("color: #e74c3c;")
                header_layout.addWidget(date_label)
            
            entry_layout.addLayout(header_layout)
            
            # Institution
            if entry.institution:
                inst_text = entry.institution
                if entry.location:
                    inst_text += f" • {entry.location}"
                
                inst_label = QLabel(inst_text)
                inst_font = QFont(settings['font_family'], settings['font_size'])
                inst_font.setItalic(True)
                inst_label.setFont(inst_font)
                inst_label.setStyleSheet("color: #7f8c8d;")
                entry_layout.addWidget(inst_label)
            
            # GPA
            if entry.gpa:
                gpa_label = QLabel(f"GPA: {entry.gpa}")
                gpa_font = QFont(settings['font_family'], settings['font_size'])
                gpa_font.setBold(True)
                gpa_label.setFont(gpa_font)
                gpa_label.setStyleSheet("color: #27ae60;")
                entry_layout.addWidget(gpa_label)
            
            layout.addWidget(entry_frame)
        
        return widget
    
    def create_skills_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create elegant skills section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(15)
        
        # Section title
        title_frame = self.create_section_title("CORE COMPETENCIES", settings)
        layout.addWidget(title_frame)
        
        skills_data = cv_data.skills_data
        
        # Skills categories in elegant cards
        categories = [
            ("Technical Skills", skills_data.technical_skills, "#3498db"),
            ("Soft Skills", skills_data.soft_skills, "#e67e22"), 
            ("Languages", skills_data.languages, "#9b59b6")
        ]
        
        for category_name, skills, color in categories:
            if not skills:
                continue
            
            category_frame = QFrame()
            category_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: #ffffff;
                    border: 1px solid #dee2e6;
                    border-top: 4px solid {color};
                    border-radius: 8px;
                    margin-bottom: 12px;
                }}
            """)
            
            category_layout = QVBoxLayout(category_frame)
            category_layout.setContentsMargins(20, 15, 20, 15)
            category_layout.setSpacing(10)
            
            # Category title
            cat_label = QLabel(category_name)
            cat_font = QFont(settings['font_family'], settings['font_size'] + 1)
            cat_font.setBold(True)
            cat_label.setFont(cat_font)
            cat_label.setStyleSheet(f"color: {color};")
            category_layout.addWidget(cat_label)
            
            # Skills with elegant formatting
            if category_name == "Languages":
                skill_texts = [f"{skill.name} - {skill.level}" if skill.level else skill.name for skill in skills]
            else:
                skill_texts = [f"{skill.name} ({skill.level})" if skill.level else skill.name for skill in skills]
            
            skills_text = " • ".join(skill_texts)
            skills_label = QLabel(skills_text)
            skills_font = QFont(settings['font_family'], settings['font_size'])
            skills_label.setFont(skills_font)
            skills_label.setWordWrap(True)
            skills_label.setStyleSheet("color: #2c3e50; line-height: 1.4;")
            category_layout.addWidget(skills_label)
            
            layout.addWidget(category_frame)
        
        return widget
    
    def create_projects_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create elegant projects section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(12)
        
        # Section title
        title_frame = self.create_section_title("NOTABLE PROJECTS", settings)
        layout.addWidget(title_frame)
        
        # Project entries
        for project in cv_data.project_entries:
            if not project.has_content():
                continue
            
            project_frame = QFrame()
            project_frame.setStyleSheet("""
                QFrame {
                    background-color: #ffffff;
                    border: 1px solid #dee2e6;
                    border-left: 4px solid #f39c12;
                    border-radius: 6px;
                    margin-bottom: 10px;
                }
            """)
            
            project_layout = QVBoxLayout(project_frame)
            project_layout.setContentsMargins(20, 15, 20, 15)
            project_layout.setSpacing(8)
            
            # Project name
            if project.name:
                name_label = QLabel(project.name)
                name_font = QFont(settings['font_family'], settings['font_size'] + 1)
                name_font.setBold(True)
                name_label.setFont(name_font)
                name_label.setStyleSheet("color: #2c3e50;")
                project_layout.addWidget(name_label)
            
            # Description
            if project.description:
                desc_label = QLabel(project.description)
                desc_font = QFont(settings['font_family'], settings['font_size'])
                desc_label.setFont(desc_font)
                desc_label.setWordWrap(True)
                desc_label.setStyleSheet("color: #2c3e50; line-height: 1.4;")
                project_layout.addWidget(desc_label)
            
            # Technologies with elegant tags
            if project.technologies:
                tech_widget = QWidget()
                tech_layout = QHBoxLayout(tech_widget)
                tech_layout.setContentsMargins(0, 5, 0, 0)
                tech_layout.setSpacing(5)
                
                tech_title = QLabel("Technologies:")
                tech_title_font = QFont(settings['font_family'], settings['font_size'] - 1)
                tech_title_font.setBold(True)
                tech_title.setStyleSheet("color: #7f8c8d;")
                tech_layout.addWidget(tech_title)
                
                for tech in project.technologies[:6]:  # Limit to 6 technologies
                    tech_tag = QLabel(tech)
                    tech_tag.setStyleSheet("""
                        QLabel {
                            background-color: #ecf0f1;
                            color: #2c3e50;
                            border: 1px solid #bdc3c7;
                            border-radius: 10px;
                            padding: 2px 8px;
                            font-size: 9pt;
                        }
                    """)
                    tech_layout.addWidget(tech_tag)
                
                tech_layout.addStretch()
                project_layout.addWidget(tech_widget)
            
            layout.addWidget(project_frame)
        
        return widget
    
    def create_section_title(self, title: str, settings: Dict[str, Any]) -> QFrame:
        """Create elegant section title frame"""
        title_frame = QFrame()
        title_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 #3498db, stop: 1 #2980b9);
                border-radius: 4px;
                margin-bottom: 10px;
            }
        """)
        
        title_layout = QHBoxLayout(title_frame)
        title_layout.setContentsMargins(15, 8, 15, 8)
        
        title_label = QLabel(title)
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: white; letter-spacing: 1px;")
        title_layout.addWidget(title_label)
        
        return title_frame
    
    def generate_html(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate HTML representation with elegant styling"""
        settings = self.merge_settings(settings)
        colors = self.get_theme_colors(settings)
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.escape_html(cv_data.contact_info.full_name)} - CV</title>
    <style>
        body {{
            font-family: {settings['font_family']}, serif;
            font-size: {settings['font_size']}pt;
            line-height: {settings['line_spacing']};
            color: #2c3e50;
            margin: 0;
            padding: 20px;
            background-color: #f8f9fa;
        }}
        
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
            border-radius: 8px;
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #2c3e50, #34495e);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .name {{
            font-size: {settings['header_font_size']}pt;
            font-weight: bold;
            margin-bottom: 8px;
            letter-spacing: 2px;
        }}
        
        .title {{
            font-size: {settings['font_size'] + 2}pt;
            font-style: italic;
            color: #bdc3c7;
            margin-bottom: 15px;
        }}
        
        .contact-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
            font-size: {settings['font_size'] - 1}pt;
        }}
        
        .contact-item {{
            color: #ecf0f1;
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .section {{
            margin-bottom: 30px;
        }}
        
        .section-title {{
            background: linear-gradient(90deg, #3498db, #2980b9);
            color: white;
            padding: 10px 20px;
            font-size: {settings['section_font_size']}pt;
            font-weight: bold;
            margin-bottom: 15px;
            border-radius: 4px;
            letter-spacing: 1px;
        }}
        
        .summary-box {{
            background-color: #f8f9fa;
            border-left: 4px solid #3498db;
            padding: 20px;
            border-radius: 4px;
            font-style: italic;
            line-height: 1.5;
        }}
        
        .entry {{
            background-color: white;
            border: 1px solid #dee2e6;
            border-radius: 6px;
            padding: 20px;
            margin-bottom: 15px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }}
        
        .entry:nth-child(even) {{
            background-color: #f8f9fa;
        }}
        
        .entry-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
        }}
        
        .entry-title {{
            font-size: {settings['font_size'] + 2}pt;
            font-weight: bold;
            color: #2c3e50;
        }}
        
        .entry-date {{
            background-color: #34495e;
            color: white;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: {settings['font_size'] - 1}pt;
            font-weight: bold;
        }}
        
        .entry-subtitle {{
            font-style: italic;
            color: #7f8c8d;
            font-weight: 500;
            margin-bottom: 8px;
        }}
        
        .entry-description {{
            margin-bottom: 10px;
            line-height: 1.4;
        }}
        
        .entry-item {{
            margin-left: 15px;
            margin-bottom: 3px;
        }}
        
        .entry-item::before {{
            content: "▶";
            color: #3498db;
            font-size: 8pt;
            margin-right: 8px;
        }}
        
        .skills-grid {{
            display: grid;
            grid-template-columns: 1fr;
            gap: 15px;
        }}
        
        .skill-category {{
            background-color: white;
            border: 1px solid #dee2e6;
            border-radius: 8px;
            padding: 20px;
        }}
        
        .skill-category.technical {{
            border-top: 4px solid #3498db;
        }}
        
        .skill-category.soft {{
            border-top: 4px solid #e67e22;
        }}
        
        .skill-category.languages {{
            border-top: 4px solid #9b59b6;
        }}
        
        .skill-category-title {{
            font-weight: bold;
            font-size: {settings['font_size'] + 1}pt;
            margin-bottom: 10px;
        }}
        
        .skill-category.technical .skill-category-title {{
            color: #3498db;
        }}
        
        .skill-category.soft .skill-category-title {{
            color: #e67e22;
        }}
        
        .skill-category.languages .skill-category-title {{
            color: #9b59b6;
        }}
        
        .skills-content {{
            line-height: 1.4;
        }}
        
        .project-entry {{
            border-left: 4px solid #f39c12;
        }}
        
        .tech-tags {{
            margin-top: 10px;
        }}
        
        .tech-tag {{
            display: inline-block;
            background-color: #ecf0f1;
            color: #2c3e50;
            border: 1px solid #bdc3c7;
            border-radius: 10px;
            padding: 2px 8px;
            margin-right: 5px;
            margin-bottom: 5px;
            font-size: {settings['font_size'] - 2}pt;
        }}
        
        .education-entry {{
            border-left: 4px solid #e74c3c;
        }}
        
        .gpa {{
            color: #27ae60;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <div class="container">
"""
        
        # Header section
        if cv_data.contact_info.has_content():
            html += '<div class="header">\n'
            
            if cv_data.contact_info.full_name:
                html += f'<div class="name">{self.escape_html(cv_data.contact_info.full_name)}</div>\n'
            
            if cv_data.contact_info.professional_title:
                html += f'<div class="title">{self.escape_html(cv_data.contact_info.professional_title)}</div>\n'
            
            html += '<div class="contact-grid">\n'
            
            contact_items = []
            if cv_data.contact_info.email:
                contact_items.append(f'<div class="contact-item">✉ {self.escape_html(cv_data.contact_info.email)}</div>')
            if cv_data.contact_info.phone:
                contact_items.append(f'<div class="contact-item">📞 {self.escape_html(cv_data.contact_info.phone)}</div>')
            if cv_data.contact_info.address:
                contact_items.append(f'<div class="contact-item">📍 {self.escape_html(cv_data.contact_info.address)}</div>')
            if cv_data.contact_info.linkedin_url:
                contact_items.append(f'<div class="contact-item">💼 <a href="{cv_data.contact_info.linkedin_url}" style="color: #3498db;">LinkedIn</a></div>')
            
            for item in contact_items:
                html += item + '\n'
            
            html += '</div>\n'
            html += '</div>\n'
        
        html += '<div class="content">\n'
        
        # Professional summary
        if cv_data.professional_summary.strip():
            html += '<div class="section">\n'
            html += '<div class="section-title">Professional Summary</div>\n'
            html += f'<div class="summary-box">{self.escape_html(cv_data.professional_summary)}</div>\n'
            html += '</div>\n'
        
        # Experience section
        if cv_data.experience_entries:
            html += '<div class="section">\n'
            html += '<div class="section-title">Professional Experience</div>\n'
            
            for entry in cv_data.experience_entries:
                if not entry.has_content():
                    continue
                
                html += '<div class="entry">\n'
                html += '<div class="entry-header">\n'
                
                if entry.job_title:
                    html += f'<div class="entry-title">{self.escape_html(entry.job_title)}</div>\n'
                
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                if date_range:
                    html += f'<div class="entry-date">{self.escape_html(date_range)}</div>\n'
                
                html += '</div>\n'
                
                if entry.company_name:
                    company_text = entry.company_name
                    if entry.location:
                        company_text += f" • {entry.location}"
                    html += f'<div class="entry-subtitle">{self.escape_html(company_text)}</div>\n'
                
                if entry.description:
                    html += f'<div class="entry-description">{self.escape_html(entry.description)}</div>\n'
                
                all_items = entry.responsibilities + entry.achievements
                for item in all_items:
                    html += f'<div class="entry-item">{self.escape_html(item)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Education section
        if cv_data.education_entries:
            html += '<div class="section">\n'
            html += '<div class="section-title">Education</div>\n'
            
            for entry in cv_data.education_entries:
                if not entry.has_content():
                    continue
                
                html += '<div class="entry education-entry">\n'
                html += '<div class="entry-header">\n'
                
                if entry.degree:
                    degree_text = entry.degree
                    if entry.field_of_study:
                        degree_text += f" in {entry.field_of_study}"
                    html += f'<div class="entry-title">{self.escape_html(degree_text)}</div>\n'
                
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                if date_range:
                    html += f'<div class="entry-date">{self.escape_html(date_range)}</div>\n'
                
                html += '</div>\n'
                
                if entry.institution:
                    inst_text = entry.institution
                    if entry.location:
                        inst_text += f" • {entry.location}"
                    html += f'<div class="entry-subtitle">{self.escape_html(inst_text)}</div>\n'
                
                if entry.gpa:
                    html += f'<div class="gpa">GPA: {self.escape_html(entry.gpa)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Skills section
        if cv_data.skills_data.has_content():
            html += '<div class="section">\n'
            html += '<div class="section-title">Core Competencies</div>\n'
            html += '<div class="skills-grid">\n'
            
            skill_categories = [
                ("Technical Skills", cv_data.skills_data.technical_skills, "technical"),
                ("Soft Skills", cv_data.skills_data.soft_skills, "soft"),
                ("Languages", cv_data.skills_data.languages, "languages")
            ]
            
            for cat_name, skills, cat_class in skill_categories:
                if skills:
                    html += f'<div class="skill-category {cat_class}">\n'
                    html += f'<div class="skill-category-title">{cat_name}</div>\n'
                    
                    if cat_name == "Languages":
                        skill_texts = [f"{skill.name} - {skill.level}" if skill.level else skill.name for skill in skills]
                    else:
                        skill_texts = [f"{skill.name} ({skill.level})" if skill.level else skill.name for skill in skills]
                    
                    skills_text = " • ".join(skill_texts)
                    html += f'<div class="skills-content">{self.escape_html(skills_text)}</div>\n'
                    html += '</div>\n'
            
            html += '</div>\n'
            html += '</div>\n'
        
        # Projects section
        if cv_data.project_entries:
            html += '<div class="section">\n'
            html += '<div class="section-title">Notable Projects</div>\n'
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                html += '<div class="entry project-entry">\n'
                
                if project.name:
                    html += f'<div class="entry-title">{self.escape_html(project.name)}</div>\n'
                
                if project.description:
                    html += f'<div class="entry-description">{self.escape_html(project.description)}</div>\n'
                
                if project.technologies:
                    html += '<div class="tech-tags">\n'
                    for tech in project.technologies[:8]:  # Limit to 8 technologies
                        html += f'<span class="tech-tag">{self.escape_html(tech)}</span>\n'
                    html += '</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        html += '</div>\n'  # Close content
        html += '</div>\n'  # Close container
        html += '</body>\n</html>'
        
        return html
    
    def generate_latex(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate LaTeX representation with elegant styling"""
        settings = self.merge_settings(settings)
        
        latex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.75in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage{xcolor}
\usepackage{tcolorbox}
\usepackage{fontawesome}

% Define colors
\definecolor{primarycolor}{RGB}{52,152,219}
\definecolor{secondarycolor}{RGB}{44,62,80}
\definecolor{accentcolor}{RGB}{231,76,60}

% Configure hyperref
\hypersetup{
    colorlinks=true,
    linkcolor=primarycolor,
    urlcolor=primarycolor
}

% Title formatting with elegant styling
\titleformat{\section}{\Large\bfseries\color{secondarycolor}}{}{0em}{}[{\color{primarycolor}\titlerule[2pt]}]
\titlespacing*{\section}{0pt}{15pt}{8pt}

% Remove page numbers
\pagestyle{empty}

% Custom environments
\newtcolorbox{summarybox}{
    colback=blue!5!white,
    colframe=blue!75!black,
    leftrule=4pt,
    rightrule=0pt,
    toprule=0pt,
    bottomrule=0pt,
    arc=0pt,
    outer arc=0pt,
    left=10pt,
    right=10pt,
    top=10pt,
    bottom=10pt
}

\newtcolorbox{entrybox}[1][]{
    colback=white,
    colframe=gray!30,
    arc=3pt,
    outer arc=0pt,
    left=15pt,
    right=15pt,
    top=10pt,
    bottom=10pt,
    #1
}

% Custom commands
\newcommand{\resumeItem}[1]{\item\small{#1}}
\newcommand{\elegantSubheading}[4]{
  \vspace{-1pt}\item
    \begin{tabular*}{0.97\textwidth}[t]{l@{\extracolsep{\fill}}r}
      \textbf{\color{secondarycolor}#1} & \colorbox{secondarycolor}{\textcolor{white}{\small\textbf{#2}}} \\
      \textit{\color{gray}#3} & \textit{\small #4} \\
    \end{tabular*}\vspace{-5pt}
}

\begin{document}

% Header with elegant background
\begin{tcolorbox}[colback=secondarycolor, coltext=white, arc=8pt, boxrule=0pt]
\begin{center}
"""
        
        # Header content
        if cv_data.contact_info.has_content():
            if cv_data.contact_info.full_name:
                latex += r"\textbf{\Huge " + self.escape_latex(cv_data.contact_info.full_name) + "}\\\\\n"
            
            if cv_data.contact_info.professional_title:
                latex += r"\textit{\Large " + self.escape_latex(cv_data.contact_info.professional_title) + "}\\\\\n"
            
            latex += r"\vspace{10pt}" + "\n"
            
            # Contact information in two columns
            latex += r"\begin{minipage}{0.45\textwidth}" + "\n"
            latex += r"\begin{flushleft}" + "\n"
            
            if cv_data.contact_info.email:
                latex += r"\faEnvelope\ " + self.escape_latex(cv_data.contact_info.email) + r"\\" + "\n"
            if cv_data.contact_info.phone:
                latex += r"\faPhone\ " + self.escape_latex(cv_data.contact_info.phone) + r"\\" + "\n"
            
            latex += r"\end{flushleft}" + "\n"
            latex += r"\end{minipage}" + "\n"
            latex += r"\hfill" + "\n"
            latex += r"\begin{minipage}{0.45\textwidth}" + "\n"
            latex += r"\begin{flushright}" + "\n"
            
            if cv_data.contact_info.address:
                latex += r"\faMapMarker\ " + self.escape_latex(cv_data.contact_info.address) + r"\\" + "\n"
            if cv_data.contact_info.linkedin_url:
                latex += r"\faLinkedin\ LinkedIn\\" + "\n"
            
            latex += r"\end{flushright}" + "\n"
            latex += r"\end{minipage}" + "\n"
        
        latex += r"\end{center}" + "\n"
        latex += r"\end{tcolorbox}" + "\n\n"
        
        # Professional Summary
        if cv_data.professional_summary.strip():
            latex += r"\section{Professional Summary}" + "\n"
            latex += r"\begin{summarybox}" + "\n"
            latex += r"\textit{" + self.escape_latex(cv_data.professional_summary) + "}\n"
            latex += r"\end{summarybox}" + "\n\n"
        
        # Experience
        if cv_data.experience_entries:
            latex += r"\section{Professional Experience}" + "\n"
            latex += r"\begin{itemize}[leftmargin=*]" + "\n"
            
            for entry in cv_data.experience_entries:
                if not entry.has_content():
                    continue
                
                job_title = self.escape_latex(entry.job_title) if entry.job_title else ""
                company = self.escape_latex(entry.company_name) if entry.company_name else ""
                location = self.escape_latex(entry.location) if entry.location else ""
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                date_range = self.escape_latex(date_range) if date_range else ""
                
                latex += f"  \\elegantSubheading{{{job_title}}}{{{date_range}}}{{{company}}}{{{location}}}\n"
                
                latex += r"  \begin{entrybox}" + "\n"
                
                if entry.description:
                    latex += f"    {self.escape_latex(entry.description)}\\\\\n"
                
                all_items = entry.responsibilities + entry.achievements
                if all_items:
                    latex += r"    \begin{itemize}[leftmargin=15pt]" + "\n"
                    for item in all_items:
                        latex += f"      \\item {self.escape_latex(item)}\n"
                    latex += r"    \end{itemize}" + "\n"
                
                latex += r"  \end{entrybox}" + "\n"
            
            latex += r"\end{itemize}" + "\n\n"
        
        # Continue with other sections using similar elegant styling...
        # Education, Skills, Projects sections would follow similar patterns
        
        latex += r"\end{document}"
        
        return latex
