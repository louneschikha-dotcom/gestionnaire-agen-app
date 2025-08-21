"""
Modern Template
Contemporary CV template with sidebar layout and modern design elements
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

class ModernTemplate(BaseTemplate):
    """Modern CV template with sidebar layout"""
    
    def __init__(self):
        super().__init__(
            name="modern",
            description="Contemporary design with sidebar layout"
        )
    
    def get_default_settings(self) -> Dict[str, Any]:
        """Get default template settings"""
        return {
            'font_family': 'Segoe UI',
            'font_size': 11,
            'line_spacing': 1.2,
            'margin_top': 15,
            'margin_bottom': 15,
            'margin_left': 10,
            'margin_right': 10,
            'header_font_size': 24,
            'section_font_size': 13,
            'theme': 'teal',
            'sidebar_width': 35,
            'show_contact_icons': True,
            'sidebar_dark': True,
            'skills_progress_bars': True
        }
    
    def generate_preview_widgets(self, cv_data: CVData, settings: Dict[str, Any] = None) -> List[QWidget]:
        """Generate preview widgets for the template"""
        settings = self.merge_settings(settings)
        widgets = []
        
        # Create main layout widget with sidebar
        main_widget = self.create_main_layout_widget(cv_data, settings)
        widgets.append(main_widget)
        
        return widgets
    
    def create_main_layout_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create main layout with sidebar and content area"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Sidebar
        sidebar = self.create_sidebar_widget(cv_data, settings)
        sidebar.setFixedWidth(int(350 * settings['sidebar_width'] / 100))
        layout.addWidget(sidebar)
        
        # Main content area
        content = self.create_content_widget(cv_data, settings)
        layout.addWidget(content)
        
        return widget
    
    def create_sidebar_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create sidebar with contact info and skills"""
        sidebar = QFrame()
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #34495e;
                color: white;
            }
        """)
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Profile section
        if cv_data.contact_info.has_content():
            profile_section = self.create_profile_section(cv_data, settings)
            layout.addWidget(profile_section)
        
        # Contact section
        if cv_data.contact_info.has_content():
            contact_section = self.create_sidebar_contact_section(cv_data, settings)
            layout.addWidget(contact_section)
        
        # Skills section
        if cv_data.skills_data.has_content():
            skills_section = self.create_sidebar_skills_section(cv_data, settings)
            layout.addWidget(skills_section)
        
        # Languages section
        if cv_data.skills_data.languages:
            languages_section = self.create_sidebar_languages_section(cv_data, settings)
            layout.addWidget(languages_section)
        
        layout.addStretch()
        
        return sidebar
    
    def create_profile_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create profile section for sidebar"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        contact = cv_data.contact_info
        
        # Name
        if contact.full_name:
            name_label = QLabel(contact.full_name.upper())
            name_font = QFont(settings['font_family'], 16)
            name_font.setBold(True)
            name_label.setFont(name_font)
            name_label.setAlignment(Qt.AlignCenter)
            name_label.setStyleSheet("color: white; margin-bottom: 5px; letter-spacing: 1px;")
            layout.addWidget(name_label)
        
        # Professional title
        if contact.professional_title:
            title_label = QLabel(contact.professional_title)
            title_font = QFont(settings['font_family'], 12)
            title_label.setFont(title_font)
            title_label.setAlignment(Qt.AlignCenter)
            title_label.setStyleSheet("color: #bdc3c7; margin-bottom: 10px;")
            layout.addWidget(title_label)
        
        # Separator line
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet("border: 1px solid #7f8c8d; margin: 10px 0;")
        layout.addWidget(separator)
        
        return widget
    
    def create_sidebar_contact_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create contact section for sidebar"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("CONTACT")
        title_font = QFont(settings['font_family'], 11)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #3498db; margin-bottom: 10px; letter-spacing: 1px;")
        layout.addWidget(title_label)
        
        contact = cv_data.contact_info
        
        # Contact items
        contact_items = [
            ("📧", contact.email),
            ("📱", contact.phone),
            ("📍", contact.address),
            ("💼", "LinkedIn" if contact.linkedin_url else ""),
            ("🌐", "Website" if contact.website_url else ""),
            ("💻", "GitHub" if contact.github_url else "")
        ]
        
        for icon, text in contact_items:
            if text:
                item_widget = QWidget()
                item_layout = QHBoxLayout(item_widget)
                item_layout.setContentsMargins(0, 0, 0, 0)
                item_layout.setSpacing(10)
                
                icon_label = QLabel(icon)
                icon_label.setFixedWidth(20)
                icon_label.setStyleSheet("color: #3498db; font-size: 12pt;")
                item_layout.addWidget(icon_label)
                
                text_label = QLabel(text)
                text_font = QFont(settings['font_family'], 9)
                text_label.setFont(text_font)
                text_label.setStyleSheet("color: #ecf0f1;")
                text_label.setWordWrap(True)
                item_layout.addWidget(text_label)
                
                layout.addWidget(item_widget)
        
        return widget
    
    def create_sidebar_skills_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create skills section for sidebar"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("SKILLS")
        title_font = QFont(settings['font_family'], 11)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #3498db; margin-bottom: 10px; letter-spacing: 1px;")
        layout.addWidget(title_label)
        
        # Technical skills with progress bars
        for skill in cv_data.skills_data.technical_skills[:8]:  # Limit to 8 skills
            skill_widget = self.create_skill_item(skill.name, skill.level, settings)
            layout.addWidget(skill_widget)
        
        return widget
    
    def create_sidebar_languages_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create languages section for sidebar"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("LANGUAGES")
        title_font = QFont(settings['font_family'], 11)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #3498db; margin-bottom: 10px; letter-spacing: 1px;")
        layout.addWidget(title_label)
        
        # Languages
        for language in cv_data.skills_data.languages:
            lang_widget = QWidget()
            lang_layout = QVBoxLayout(lang_widget)
            lang_layout.setContentsMargins(0, 0, 0, 5)
            lang_layout.setSpacing(2)
            
            # Language name
            name_label = QLabel(language.name)
            name_font = QFont(settings['font_family'], 9)
            name_font.setBold(True)
            name_label.setFont(name_font)
            name_label.setStyleSheet("color: #ecf0f1;")
            lang_layout.addWidget(name_label)
            
            # Proficiency level
            if language.level:
                level_label = QLabel(language.level)
                level_font = QFont(settings['font_family'], 8)
                level_label.setFont(level_font)
                level_label.setStyleSheet("color: #bdc3c7; font-style: italic;")
                lang_layout.addWidget(level_label)
            
            layout.addWidget(lang_widget)
        
        return widget
    
    def create_skill_item(self, skill_name: str, skill_level: str, settings: Dict[str, Any]) -> QWidget:
        """Create individual skill item with progress bar"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 5)
        layout.setSpacing(3)
        
        # Skill name
        name_label = QLabel(skill_name)
        name_font = QFont(settings['font_family'], 9)
        name_font.setBold(True)
        name_label.setFont(name_font)
        name_label.setStyleSheet("color: #ecf0f1;")
        layout.addWidget(name_label)
        
        # Progress bar
        progress_widget = QWidget()
        progress_widget.setFixedHeight(6)
        
        # Convert skill level to percentage
        level_map = {
            "Beginner": 25,
            "Intermediate": 50,
            "Advanced": 75,
            "Expert": 100
        }
        
        level_percentage = level_map.get(skill_level, 50)
        
        progress_widget.setStyleSheet(f"""
            QWidget {{
                background-color: #2c3e50;
                border-radius: 3px;
            }}
            QWidget::before {{
                content: "";
                background-color: #3498db;
                width: {level_percentage}%;
                height: 100%;
                border-radius: 3px;
            }}
        """)
        
        layout.addWidget(progress_widget)
        
        return widget
    
    def create_content_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create main content area"""
        widget = QWidget()
        widget.setStyleSheet("background-color: white; padding: 20px;")
        
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(30, 20, 20, 20)
        layout.setSpacing(20)
        
        # Professional summary
        if cv_data.professional_summary.strip():
            summary_widget = self.create_content_summary_section(cv_data, settings)
            layout.addWidget(summary_widget)
        
        # Experience section
        if cv_data.experience_entries:
            experience_widget = self.create_content_experience_section(cv_data, settings)
            layout.addWidget(experience_widget)
        
        # Education section
        if cv_data.education_entries:
            education_widget = self.create_content_education_section(cv_data, settings)
            layout.addWidget(education_widget)
        
        # Projects section
        if cv_data.project_entries:
            projects_widget = self.create_content_projects_section(cv_data, settings)
            layout.addWidget(projects_widget)
        
        layout.addStretch()
        
        return widget
    
    def create_content_summary_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create summary section for main content"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        # Section title
        title_widget = self.create_content_section_title("PROFESSIONAL SUMMARY", settings)
        layout.addWidget(title_widget)
        
        # Summary text
        summary_label = QLabel(cv_data.professional_summary)
        summary_font = QFont(settings['font_family'], settings['font_size'])
        summary_label.setFont(summary_font)
        summary_label.setWordWrap(True)
        summary_label.setStyleSheet("color: #2c3e50; line-height: 1.5; padding: 10px; background-color: #f8f9fa; border-radius: 5px;")
        layout.addWidget(summary_label)
        
        return widget
    
    def create_content_experience_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create experience section for main content"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(15)
        
        # Section title
        title_widget = self.create_content_section_title("EXPERIENCE", settings)
        layout.addWidget(title_widget)
        
        # Experience entries
        for entry in cv_data.experience_entries:
            if not entry.has_content():
                continue
            
            entry_widget = QWidget()
            entry_layout = QVBoxLayout(entry_widget)
            entry_layout.setContentsMargins(0, 0, 0, 10)
            entry_layout.setSpacing(5)
            
            # Job title and company
            header_layout = QHBoxLayout()
            
            if entry.job_title:
                job_label = QLabel(entry.job_title)
                job_font = QFont(settings['font_family'], settings['font_size'] + 2)
                job_font.setBold(True)
                job_label.setFont(job_font)
                job_label.setStyleSheet("color: #2c3e50;")
                header_layout.addWidget(job_label)
            
            header_layout.addStretch()
            
            # Date range
            date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
            if date_range:
                date_label = QLabel(date_range)
                date_font = QFont(settings['font_family'], settings['font_size'])
                date_font.setBold(True)
                date_label.setFont(date_font)
                date_label.setStyleSheet("color: #3498db;")
                header_layout.addWidget(date_label)
            
            entry_layout.addLayout(header_layout)
            
            # Company and location
            if entry.company_name:
                company_text = entry.company_name
                if entry.location:
                    company_text += f" • {entry.location}"
                
                company_label = QLabel(company_text)
                company_font = QFont(settings['font_family'], settings['font_size'])
                company_font.setItalic(True)
                company_label.setFont(company_font)
                company_label.setStyleSheet("color: #7f8c8d; margin-bottom: 8px;")
                entry_layout.addWidget(company_label)
            
            # Description
            if entry.description:
                desc_label = QLabel(entry.description)
                desc_font = QFont(settings['font_family'], settings['font_size'])
                desc_label.setFont(desc_font)
                desc_label.setWordWrap(True)
                desc_label.setStyleSheet("color: #2c3e50; margin-bottom: 5px;")
                entry_layout.addWidget(desc_label)
            
            # Responsibilities and achievements
            all_items = entry.responsibilities + entry.achievements
            if all_items:
                for item in all_items:
                    item_widget = QWidget()
                    item_layout = QHBoxLayout(item_widget)
                    item_layout.setContentsMargins(0, 0, 0, 0)
                    item_layout.setSpacing(8)
                    
                    # Modern bullet point
                    bullet_label = QLabel("▸")
                    bullet_label.setStyleSheet("color: #3498db; font-size: 10pt; font-weight: bold;")
                    item_layout.addWidget(bullet_label)
                    
                    item_label = QLabel(item)
                    item_font = QFont(settings['font_family'], settings['font_size'])
                    item_label.setFont(item_font)
                    item_label.setWordWrap(True)
                    item_label.setStyleSheet("color: #2c3e50;")
                    item_layout.addWidget(item_label)
                    
                    entry_layout.addWidget(item_widget)
            
            # Add separator line
            separator = QFrame()
            separator.setFrameShape(QFrame.HLine)
            separator.setStyleSheet("border: 1px solid #ecf0f1; margin: 10px 0;")
            entry_layout.addWidget(separator)
            
            layout.addWidget(entry_widget)
        
        return widget
    
    def create_content_education_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create education section for main content"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        
        # Section title
        title_widget = self.create_content_section_title("EDUCATION", settings)
        layout.addWidget(title_widget)
        
        # Education entries
        for entry in cv_data.education_entries:
            if not entry.has_content():
                continue
            
            entry_widget = QWidget()
            entry_layout = QVBoxLayout(entry_widget)
            entry_layout.setContentsMargins(0, 0, 0, 8)
            entry_layout.setSpacing(3)
            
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
                date_label.setStyleSheet("color: #3498db;")
                header_layout.addWidget(date_label)
            
            entry_layout.addLayout(header_layout)
            
            # Institution and location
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
            
            layout.addWidget(entry_widget)
        
        return widget
    
    def create_content_projects_section(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create projects section for main content"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        
        # Section title
        title_widget = self.create_content_section_title("PROJECTS", settings)
        layout.addWidget(title_widget)
        
        # Project entries
        for project in cv_data.project_entries:
            if not project.has_content():
                continue
            
            project_widget = QWidget()
            project_layout = QVBoxLayout(project_widget)
            project_layout.setContentsMargins(0, 0, 0, 8)
            project_layout.setSpacing(5)
            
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
                desc_label.setStyleSheet("color: #2c3e50; margin-bottom: 5px;")
                project_layout.addWidget(desc_label)
            
            # Technologies
            if project.technologies:
                tech_widget = QWidget()
                tech_layout = QHBoxLayout(tech_widget)
                tech_layout.setContentsMargins(0, 0, 0, 0)
                tech_layout.setSpacing(5)
                
                tech_label = QLabel("Tech:")
                tech_label_font = QFont(settings['font_family'], settings['font_size'] - 1)
                tech_label_font.setBold(True)
                tech_label.setFont(tech_label_font)
                tech_label.setStyleSheet("color: #7f8c8d;")
                tech_layout.addWidget(tech_label)
                
                for tech in project.technologies[:5]:  # Limit to 5 technologies
                    tech_tag = QLabel(tech)
                    tech_tag.setStyleSheet("""
                        QLabel {
                            background-color: #3498db;
                            color: white;
                            border-radius: 8px;
                            padding: 2px 6px;
                            font-size: 8pt;
                            font-weight: bold;
                        }
                    """)
                    tech_layout.addWidget(tech_tag)
                
                tech_layout.addStretch()
                project_layout.addWidget(tech_widget)
            
            layout.addWidget(project_widget)
        
        return widget
    
    def create_content_section_title(self, title: str, settings: Dict[str, Any]) -> QWidget:
        """Create section title for main content"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        # Title text
        title_label = QLabel(title)
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50;")
        layout.addWidget(title_label)
        
        # Decorative line
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("border: 2px solid #3498db; margin-top: 8px;")
        layout.addWidget(line)
        
        return widget
    
    def generate_html(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate HTML representation of the modern template"""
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
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: {settings['font_family']}, sans-serif;
            font-size: {settings['font_size']}pt;
            line-height: {settings['line_spacing']};
            color: #2c3e50;
            background-color: #ecf0f1;
        }}
        
        .container {{
            display: flex;
            max-width: 1000px;
            margin: 20px auto;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
            border-radius: 8px;
            overflow: hidden;
        }}
        
        .sidebar {{
            background-color: #34495e;
            color: white;
            width: {settings['sidebar_width']}%;
            padding: 30px 25px;
        }}
        
        .profile {{
            text-align: center;
            margin-bottom: 30px;
        }}
        
        .name {{
            font-size: 16pt;
            font-weight: bold;
            margin-bottom: 8px;
            letter-spacing: 1px;
            text-transform: uppercase;
        }}
        
        .title {{
            font-size: 12pt;
            color: #bdc3c7;
            margin-bottom: 15px;
        }}
        
        .separator {{
            border-top: 1px solid #7f8c8d;
            margin: 15px 0;
        }}
        
        .sidebar-section {{
            margin-bottom: 25px;
        }}
        
        .sidebar-title {{
            color: #3498db;
            font-size: 11pt;
            font-weight: bold;
            margin-bottom: 15px;
            letter-spacing: 1px;
        }}
        
        .contact-item {{
            display: flex;
            align-items: center;
            margin-bottom: 8px;
            font-size: 9pt;
        }}
        
        .contact-icon {{
            width: 20px;
            margin-right: 10px;
            color: #3498db;
        }}
        
        .skill-item {{
            margin-bottom: 12px;
        }}
        
        .skill-name {{
            font-size: 9pt;
            font-weight: bold;
            margin-bottom: 3px;
        }}
        
        .skill-bar {{
            height: 6px;
            background-color: #2c3e50;
            border-radius: 3px;
            overflow: hidden;
        }}
        
        .skill-progress {{
            height: 100%;
            background-color: #3498db;
            border-radius: 3px;
        }}
        
        .language-item {{
            margin-bottom: 8px;
        }}
        
        .language-name {{
            font-size: 9pt;
            font-weight: bold;
            color: #ecf0f1;
        }}
        
        .language-level {{
            font-size: 8pt;
            color: #bdc3c7;
            font-style: italic;
        }}
        
        .content {{
            flex: 1;
            padding: 30px;
        }}
        
        .content-section {{
            margin-bottom: 25px;
        }}
        
        .content-title {{
            display: flex;
            align-items: center;
            margin-bottom: 15px;
        }}
        
        .content-title h2 {{
            font-size: {settings['section_font_size']}pt;
            font-weight: bold;
            color: #2c3e50;
            margin-right: 15px;
        }}
        
        .content-title-line {{
            flex: 1;
            height: 2px;
            background-color: #3498db;
            margin-top: 4px;
        }}
        
        .summary-box {{
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            line-height: 1.5;
        }}
        
        .entry {{
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 1px solid #ecf0f1;
        }}
        
        .entry:last-child {{
            border-bottom: none;
        }}
        
        .entry-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 5px;
        }}
        
        .entry-title {{
            font-size: {settings['font_size'] + 2}pt;
            font-weight: bold;
            color: #2c3e50;
        }}
        
        .entry-date {{
            color: #3498db;
            font-weight: bold;
        }}
        
        .entry-subtitle {{
            color: #7f8c8d;
            font-style: italic;
            margin-bottom: 8px;
        }}
        
        .entry-description {{
            margin-bottom: 8px;
        }}
        
        .entry-item {{
            display: flex;
            align-items: flex-start;
            margin-bottom: 3px;
        }}
        
        .entry-bullet {{
            color: #3498db;
            font-weight: bold;
            margin-right: 8px;
            margin-top: 2px;
        }}
        
        .tech-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 5px;
            margin-top: 8px;
        }}
        
        .tech-tag {{
            background-color: #3498db;
            color: white;
            padding: 2px 6px;
            border-radius: 8px;
            font-size: 8pt;
            font-weight: bold;
        }}
        
        .gpa {{
            color: #27ae60;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="sidebar">
"""
        
        # Profile section
        if cv_data.contact_info.has_content():
            html += '<div class="profile">\n'
            
            if cv_data.contact_info.full_name:
                html += f'<div class="name">{self.escape_html(cv_data.contact_info.full_name)}</div>\n'
            
            if cv_data.contact_info.professional_title:
                html += f'<div class="title">{self.escape_html(cv_data.contact_info.professional_title)}</div>\n'
            
            html += '<div class="separator"></div>\n'
            html += '</div>\n'
        
        # Contact section
        if cv_data.contact_info.has_content():
            html += '<div class="sidebar-section">\n'
            html += '<div class="sidebar-title">CONTACT</div>\n'
            
            contact_items = [
                ("📧", cv_data.contact_info.email),
                ("📱", cv_data.contact_info.phone),
                ("📍", cv_data.contact_info.address),
                ("💼", "LinkedIn" if cv_data.contact_info.linkedin_url else ""),
                ("🌐", "Website" if cv_data.contact_info.website_url else ""),
                ("💻", "GitHub" if cv_data.contact_info.github_url else "")
            ]
            
            for icon, text in contact_items:
                if text:
                    html += f'<div class="contact-item">\n'
                    html += f'<div class="contact-icon">{icon}</div>\n'
                    html += f'<div>{self.escape_html(text)}</div>\n'
                    html += '</div>\n'
            
            html += '</div>\n'
        
        # Skills section
        if cv_data.skills_data.technical_skills:
            html += '<div class="sidebar-section">\n'
            html += '<div class="sidebar-title">SKILLS</div>\n'
            
            level_map = {"Beginner": 25, "Intermediate": 50, "Advanced": 75, "Expert": 100}
            
            for skill in cv_data.skills_data.technical_skills[:8]:  # Limit to 8 skills
                level_percentage = level_map.get(skill.level, 50)
                
                html += '<div class="skill-item">\n'
                html += f'<div class="skill-name">{self.escape_html(skill.name)}</div>\n'
                html += '<div class="skill-bar">\n'
                html += f'<div class="skill-progress" style="width: {level_percentage}%;"></div>\n'
                html += '</div>\n'
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Languages section
        if cv_data.skills_data.languages:
            html += '<div class="sidebar-section">\n'
            html += '<div class="sidebar-title">LANGUAGES</div>\n'
            
            for language in cv_data.skills_data.languages:
                html += '<div class="language-item">\n'
                html += f'<div class="language-name">{self.escape_html(language.name)}</div>\n'
                if language.level:
                    html += f'<div class="language-level">{self.escape_html(language.level)}</div>\n'
                html += '</div>\n'
            
            html += '</div>\n'
        
        html += '</div>\n'  # Close sidebar
        
        # Main content
        html += '<div class="content">\n'
        
        # Professional summary
        if cv_data.professional_summary.strip():
            html += '<div class="content-section">\n'
            html += '<div class="content-title">\n'
            html += '<h2>PROFESSIONAL SUMMARY</h2>\n'
            html += '<div class="content-title-line"></div>\n'
            html += '</div>\n'
            html += f'<div class="summary-box">{self.escape_html(cv_data.professional_summary)}</div>\n'
            html += '</div>\n'
        
        # Experience section
        if cv_data.experience_entries:
            html += '<div class="content-section">\n'
            html += '<div class="content-title">\n'
            html += '<h2>EXPERIENCE</h2>\n'
            html += '<div class="content-title-line"></div>\n'
            html += '</div>\n'
            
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
                    html += '<div class="entry-item">\n'
                    html += '<div class="entry-bullet">▸</div>\n'
                    html += f'<div>{self.escape_html(item)}</div>\n'
                    html += '</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Education section
        if cv_data.education_entries:
            html += '<div class="content-section">\n'
            html += '<div class="content-title">\n'
            html += '<h2>EDUCATION</h2>\n'
            html += '<div class="content-title-line"></div>\n'
            html += '</div>\n'
            
            for entry in cv_data.education_entries:
                if not entry.has_content():
                    continue
                
                html += '<div class="entry">\n'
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
        
        # Projects section
        if cv_data.project_entries:
            html += '<div class="content-section">\n'
            html += '<div class="content-title">\n'
            html += '<h2>PROJECTS</h2>\n'
            html += '<div class="content-title-line"></div>\n'
            html += '</div>\n'
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                html += '<div class="entry">\n'
                
                if project.name:
                    html += f'<div class="entry-title">{self.escape_html(project.name)}</div>\n'
                
                if project.description:
                    html += f'<div class="entry-description">{self.escape_html(project.description)}</div>\n'
                
                if project.technologies:
                    html += '<div class="tech-tags">\n'
                    for tech in project.technologies[:5]:  # Limit to 5 technologies
                        html += f'<span class="tech-tag">{self.escape_html(tech)}</span>\n'
                    html += '</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        html += '</div>\n'  # Close content
        html += '</div>\n'  # Close container
        html += '</body>\n</html>'
        
        return html
    
    def generate_latex(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate LaTeX representation of the modern template"""
        settings = self.merge_settings(settings)
        
        latex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.5in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage{xcolor}
\usepackage{paracol}
\usepackage{fontawesome}
\usepackage{tikz}

% Define colors for modern theme
\definecolor{sidebarcolor}{RGB}{52,73,94}
\definecolor{accentcolor}{RGB}{52,152,219}
\definecolor{textcolor}{RGB}{44,62,80}

% Configure hyperref
\hypersetup{
    colorlinks=true,
    linkcolor=accentcolor,
    urlcolor=accentcolor
}

% Custom section formatting
\titleformat{\section}{\large\bfseries\color{textcolor}}{}{0em}{}[{\color{accentcolor}\titlerule[2pt]}]
\titlespacing*{\section}{0pt}{12pt}{6pt}

% Remove page numbers
\pagestyle{empty}

% Skill bar command
\newcommand{\skillbar}[2]{%
    \begin{tikzpicture}[scale=0.8]
        \fill[color=gray!30] (0,0) rectangle (4,0.3);
        \fill[color=accentcolor] (0,0) rectangle (#1*4/100,0.3);
    \end{tikzpicture}%
}

\begin{document}

% Two column layout
\columnratio{0.35}
\begin{paracol}{2}

% Left column (sidebar)
\switchcolumn[0]
\color{white}
\pagecolor{sidebarcolor}

% Profile section
\begin{center}
"""
        
        # Profile section in sidebar
        if cv_data.contact_info.has_content():
            if cv_data.contact_info.full_name:
                latex += r"\textbf{\Large " + self.escape_latex(cv_data.contact_info.full_name.upper()) + "}\\\\\n"
            
            if cv_data.contact_info.professional_title:
                latex += r"\textit{" + self.escape_latex(cv_data.contact_info.professional_title) + "}\\\\\n"
            
            latex += r"\vspace{15pt}" + "\n"
        
        latex += r"\end{center}" + "\n\n"
        
        # Contact section
        if cv_data.contact_info.has_content():
            latex += r"\textbf{\color{accentcolor}CONTACT}" + "\n\n"
            
            if cv_data.contact_info.email:
                latex += r"\faEnvelope\ " + self.escape_latex(cv_data.contact_info.email) + r"\\" + "\n"
            if cv_data.contact_info.phone:
                latex += r"\faPhone\ " + self.escape_latex(cv_data.contact_info.phone) + r"\\" + "\n"
            if cv_data.contact_info.address:
                latex += r"\faMapMarker\ " + self.escape_latex(cv_data.contact_info.address) + r"\\" + "\n"
            if cv_data.contact_info.linkedin_url:
                latex += r"\faLinkedin\ LinkedIn\\" + "\n"
            
            latex += r"\vspace{15pt}" + "\n\n"
        
        # Skills section
        if cv_data.skills_data.technical_skills:
            latex += r"\textbf{\color{accentcolor}SKILLS}" + "\n\n"
            
            level_map = {"Beginner": 25, "Intermediate": 50, "Advanced": 75, "Expert": 100}
            
            for skill in cv_data.skills_data.technical_skills[:8]:  # Limit to 8 skills
                skill_name = self.escape_latex(skill.name)
                level_percentage = level_map.get(skill.level, 50)
                
                latex += f"\\textbf{{{skill_name}}}\\\\\n"
                latex += f"\\skillbar{{{level_percentage}}}\\\\\n"
                latex += r"\vspace{5pt}" + "\n"
            
            latex += r"\vspace{10pt}" + "\n"
        
        # Languages section
        if cv_data.skills_data.languages:
            latex += r"\textbf{\color{accentcolor}LANGUAGES}" + "\n\n"
            
            for language in cv_data.skills_data.languages:
                latex += f"\\textbf{{{self.escape_latex(language.name)}}}\\\\\n"
                if language.level:
                    latex += f"\\textit{{{self.escape_latex(language.level)}}}\\\\\n"
                latex += r"\vspace{5pt}" + "\n"
        
        # Switch to right column
        latex += r"\switchcolumn[1]" + "\n"
        latex += r"\color{textcolor}" + "\n\n"
        
        # Professional Summary
        if cv_data.professional_summary.strip():
            latex += r"\section{Professional Summary}" + "\n"
            latex += self.escape_latex(cv_data.professional_summary) + "\n\n"
        
        # Experience
        if cv_data.experience_entries:
            latex += r"\section{Experience}" + "\n"
            
            for entry in cv_data.experience_entries:
                if not entry.has_content():
                    continue
                
                job_title = self.escape_latex(entry.job_title) if entry.job_title else ""
                company = self.escape_latex(entry.company_name) if entry.company_name else ""
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                date_range = self.escape_latex(date_range) if date_range else ""
                
                latex += f"\\textbf{{{job_title}}} \\hfill \\textbf{{\\color{{accentcolor}}{date_range}}}\\\\\n"
                latex += f"\\textit{{{company}}}\\\\\n"
                
                if entry.description:
                    latex += self.escape_latex(entry.description) + "\\\\\n"
                
                all_items = entry.responsibilities + entry.achievements
                if all_items:
                    latex += r"\begin{itemize}[leftmargin=15pt]" + "\n"
                    for item in all_items:
                        latex += f"  \\item {self.escape_latex(item)}\n"
                    latex += r"\end{itemize}" + "\n"
                
                latex += r"\vspace{10pt}" + "\n"
        
        # Education
        if cv_data.education_entries:
            latex += r"\section{Education}" + "\n"
            
            for entry in cv_data.education_entries:
                if not entry.has_content():
                    continue
                
                degree = self.escape_latex(entry.degree) if entry.degree else ""
                if entry.field_of_study:
                    degree += f" in {self.escape_latex(entry.field_of_study)}"
                
                institution = self.escape_latex(entry.institution) if entry.institution else ""
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                date_range = self.escape_latex(date_range) if date_range else ""
                
                latex += f"\\textbf{{{degree}}} \\hfill \\textbf{{\\color{{accentcolor}}{date_range}}}\\\\\n"
                latex += f"\\textit{{{institution}}}\\\\\n"
                
                if entry.gpa:
                    latex += f"GPA: {self.escape_latex(entry.gpa)}\\\\\n"
                
                latex += r"\vspace{10pt}" + "\n"
        
        # Projects
        if cv_data.project_entries:
            latex += r"\section{Projects}" + "\n"
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                if project.name:
                    latex += f"\\textbf{{{self.escape_latex(project.name)}}}\\\\\n"
                
                if project.description:
                    latex += self.escape_latex(project.description) + "\\\\\n"
                
                if project.technologies:
                    tech_text = "Technologies: " + ", ".join(project.technologies[:5])
                    latex += f"\\textit{{{self.escape_latex(tech_text)}}}\\\\\n"
                
                latex += r"\vspace{8pt}" + "\n"
        
        latex += r"\end{paracol}" + "\n"
        latex += r"\end{document}"
        
        return latex
