"""
Minimal Template
Clean and simple CV template focusing on content clarity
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

class MinimalTemplate(BaseTemplate):
    """Minimal CV template with clean, simple design"""
    
    def __init__(self):
        super().__init__(
            name="minimal",
            description="Clean and simple design focusing on content clarity"
        )
    
    def get_default_settings(self) -> Dict[str, Any]:
        """Get default template settings"""
        return {
            'font_family': 'Arial',
            'font_size': 11,
            'line_spacing': 1.2,
            'margin_top': 20,
            'margin_bottom': 20,
            'margin_left': 15,
            'margin_right': 15,
            'header_font_size': 16,
            'section_font_size': 14,
            'theme': 'blue',
            'show_contact_icons': False,
            'compact_layout': False
        }
    
    def generate_preview_widgets(self, cv_data: CVData, settings: Dict[str, Any] = None) -> List[QWidget]:
        """Generate preview widgets for the template"""
        settings = self.merge_settings(settings)
        widgets = []
        
        # Contact header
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
        """Create header widget with contact information"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(5)
        
        contact = cv_data.contact_info
        
        # Name
        if contact.full_name:
            name_label = QLabel(contact.full_name.upper())
            name_font = QFont(settings['font_family'], settings['header_font_size'])
            name_font.setBold(True)
            name_label.setFont(name_font)
            name_label.setAlignment(Qt.AlignCenter)
            name_label.setStyleSheet("color: #2c3e50; margin-bottom: 5px;")
            layout.addWidget(name_label)
        
        # Professional title
        if contact.professional_title:
            title_label = QLabel(contact.professional_title)
            title_font = QFont(settings['font_family'], settings['font_size'] + 1)
            title_label.setFont(title_font)
            title_label.setAlignment(Qt.AlignCenter)
            title_label.setStyleSheet("color: #7f8c8d; margin-bottom: 10px;")
            layout.addWidget(title_label)
        
        # Contact line
        contact_line = self.format_contact_line(cv_data)
        if contact_line:
            contact_label = QLabel(contact_line)
            contact_font = QFont(settings['font_family'], settings['font_size'])
            contact_label.setFont(contact_font)
            contact_label.setAlignment(Qt.AlignCenter)
            contact_label.setStyleSheet("color: #34495e;")
            layout.addWidget(contact_label)
        
        # URLs
        urls = []
        if contact.linkedin_url:
            urls.append(contact.linkedin_url)
        if contact.website_url:
            urls.append(contact.website_url)
        if contact.github_url:
            urls.append(contact.github_url)
        
        if urls:
            url_label = QLabel(" | ".join(urls))
            url_font = QFont(settings['font_family'], settings['font_size'] - 1)
            url_label.setFont(url_font)
            url_label.setAlignment(Qt.AlignCenter)
            url_label.setStyleSheet("color: #3498db;")
            layout.addWidget(url_label)
        
        # Separator line
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet("border: 1px solid #bdc3c7;")
        layout.addWidget(separator)
        
        return widget
    
    def create_summary_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create professional summary widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("PROFESSIONAL SUMMARY")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 3px;")
        layout.addWidget(title_label)
        
        # Summary content
        summary_label = QLabel(cv_data.professional_summary)
        summary_font = QFont(settings['font_family'], settings['font_size'])
        summary_label.setFont(summary_font)
        summary_label.setWordWrap(True)
        summary_label.setStyleSheet("color: #2c3e50; line-height: 1.4;")
        layout.addWidget(summary_label)
        
        return widget
    
    def create_experience_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create experience section widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(12)
        
        # Section title
        title_label = QLabel("PROFESSIONAL EXPERIENCE")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 3px;")
        layout.addWidget(title_label)
        
        # Experience entries
        for entry in cv_data.experience_entries:
            if not entry.has_content():
                continue
            
            entry_widget = QWidget()
            entry_layout = QVBoxLayout(entry_widget)
            entry_layout.setContentsMargins(0, 0, 0, 8)
            entry_layout.setSpacing(3)
            
            # Job title and company
            header_layout = QHBoxLayout()
            
            if entry.job_title:
                job_label = QLabel(entry.job_title)
                job_font = QFont(settings['font_family'], settings['font_size'] + 1)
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
                date_label.setFont(date_font)
                date_label.setStyleSheet("color: #7f8c8d;")
                header_layout.addWidget(date_label)
            
            entry_layout.addLayout(header_layout)
            
            # Company and location
            if entry.company_name:
                company_text = entry.company_name
                if entry.location:
                    company_text += f" | {entry.location}"
                
                company_label = QLabel(company_text)
                company_font = QFont(settings['font_family'], settings['font_size'])
                company_font.setItalic(True)
                company_label.setFont(company_font)
                company_label.setStyleSheet("color: #34495e;")
                entry_layout.addWidget(company_label)
            
            # Description
            if entry.description:
                desc_label = QLabel(entry.description)
                desc_font = QFont(settings['font_family'], settings['font_size'])
                desc_label.setFont(desc_font)
                desc_label.setWordWrap(True)
                desc_label.setStyleSheet("color: #2c3e50; margin-top: 5px;")
                entry_layout.addWidget(desc_label)
            
            # Responsibilities and achievements
            all_items = entry.responsibilities + entry.achievements
            if all_items:
                for item in all_items:
                    item_label = QLabel(f"• {item}")
                    item_font = QFont(settings['font_family'], settings['font_size'])
                    item_label.setFont(item_font)
                    item_label.setWordWrap(True)
                    item_label.setStyleSheet("color: #2c3e50; margin-left: 10px;")
                    entry_layout.addWidget(item_label)
            
            layout.addWidget(entry_widget)
        
        return widget
    
    def create_education_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create education section widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(10)
        
        # Section title
        title_label = QLabel("EDUCATION")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 3px;")
        layout.addWidget(title_label)
        
        # Education entries
        for entry in cv_data.education_entries:
            if not entry.has_content():
                continue
            
            entry_widget = QWidget()
            entry_layout = QVBoxLayout(entry_widget)
            entry_layout.setContentsMargins(0, 0, 0, 5)
            entry_layout.setSpacing(2)
            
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
                date_label.setFont(date_font)
                date_label.setStyleSheet("color: #7f8c8d;")
                header_layout.addWidget(date_label)
            
            entry_layout.addLayout(header_layout)
            
            # Institution and location
            if entry.institution:
                inst_text = entry.institution
                if entry.location:
                    inst_text += f" | {entry.location}"
                
                inst_label = QLabel(inst_text)
                inst_font = QFont(settings['font_family'], settings['font_size'])
                inst_font.setItalic(True)
                inst_label.setFont(inst_font)
                inst_label.setStyleSheet("color: #34495e;")
                entry_layout.addWidget(inst_label)
            
            # GPA
            if entry.gpa:
                gpa_label = QLabel(f"GPA: {entry.gpa}")
                gpa_font = QFont(settings['font_family'], settings['font_size'])
                gpa_label.setFont(gpa_font)
                gpa_label.setStyleSheet("color: #2c3e50;")
                entry_layout.addWidget(gpa_label)
            
            layout.addWidget(entry_widget)
        
        return widget
    
    def create_skills_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create skills section widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("SKILLS")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 3px;")
        layout.addWidget(title_label)
        
        skills_data = cv_data.skills_data
        
        # Technical skills
        if skills_data.technical_skills:
            tech_label = QLabel("Technical:")
            tech_font = QFont(settings['font_family'], settings['font_size'])
            tech_font.setBold(True)
            tech_label.setFont(tech_font)
            tech_label.setStyleSheet("color: #2c3e50;")
            layout.addWidget(tech_label)
            
            tech_skills = self.format_skills_list(skills_data, "technical")
            tech_text = ", ".join(tech_skills)
            
            tech_content = QLabel(tech_text)
            tech_content_font = QFont(settings['font_family'], settings['font_size'])
            tech_content.setFont(tech_content_font)
            tech_content.setWordWrap(True)
            tech_content.setStyleSheet("color: #2c3e50; margin-left: 10px; margin-bottom: 5px;")
            layout.addWidget(tech_content)
        
        # Soft skills
        if skills_data.soft_skills:
            soft_label = QLabel("Soft Skills:")
            soft_font = QFont(settings['font_family'], settings['font_size'])
            soft_font.setBold(True)
            soft_label.setFont(soft_font)
            soft_label.setStyleSheet("color: #2c3e50;")
            layout.addWidget(soft_label)
            
            soft_skills = self.format_skills_list(skills_data, "soft")
            soft_text = ", ".join(soft_skills)
            
            soft_content = QLabel(soft_text)
            soft_content_font = QFont(settings['font_family'], settings['font_size'])
            soft_content.setFont(soft_content_font)
            soft_content.setWordWrap(True)
            soft_content.setStyleSheet("color: #2c3e50; margin-left: 10px; margin-bottom: 5px;")
            layout.addWidget(soft_content)
        
        # Languages
        if skills_data.languages:
            lang_label = QLabel("Languages:")
            lang_font = QFont(settings['font_family'], settings['font_size'])
            lang_font.setBold(True)
            lang_label.setFont(lang_font)
            lang_label.setStyleSheet("color: #2c3e50;")
            layout.addWidget(lang_label)
            
            lang_skills = self.format_skills_list(skills_data, "languages")
            lang_text = ", ".join(lang_skills)
            
            lang_content = QLabel(lang_text)
            lang_content_font = QFont(settings['font_family'], settings['font_size'])
            lang_content.setFont(lang_content_font)
            lang_content.setWordWrap(True)
            lang_content.setStyleSheet("color: #2c3e50; margin-left: 10px;")
            layout.addWidget(lang_content)
        
        return widget
    
    def create_projects_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create projects section widget"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 15)
        layout.setSpacing(10)
        
        # Section title
        title_label = QLabel("PROJECTS")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 3px;")
        layout.addWidget(title_label)
        
        # Project entries
        for project in cv_data.project_entries:
            if not project.has_content():
                continue
            
            project_widget = QWidget()
            project_layout = QVBoxLayout(project_widget)
            project_layout.setContentsMargins(0, 0, 0, 5)
            project_layout.setSpacing(2)
            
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
                desc_label.setStyleSheet("color: #2c3e50;")
                project_layout.addWidget(desc_label)
            
            # Technologies
            if project.technologies:
                tech_text = "Technologies: " + ", ".join(project.technologies)
                tech_label = QLabel(tech_text)
                tech_font = QFont(settings['font_family'], settings['font_size'])
                tech_font.setItalic(True)
                tech_label.setFont(tech_font)
                tech_label.setStyleSheet("color: #7f8c8d;")
                project_layout.addWidget(tech_label)
            
            layout.addWidget(project_widget)
        
        return widget
    
    def generate_html(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate HTML representation of the CV"""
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
            font-family: {settings['font_family']}, sans-serif;
            font-size: {settings['font_size']}pt;
            line-height: {settings['line_spacing']};
            color: {colors['text']};
            margin: {settings['margin_top']}px {settings['margin_right']}px {settings['margin_bottom']}px {settings['margin_left']}px;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 25px;
            border-bottom: 2px solid {colors['primary']};
            padding-bottom: 15px;
        }}
        
        .name {{
            font-size: {settings['header_font_size']}pt;
            font-weight: bold;
            color: {colors['secondary']};
            text-transform: uppercase;
            margin-bottom: 5px;
        }}
        
        .title {{
            font-size: {settings['font_size'] + 1}pt;
            color: {colors['text']};
            margin-bottom: 10px;
        }}
        
        .contact {{
            color: {colors['text']};
            margin-bottom: 5px;
        }}
        
        .urls {{
            color: {colors['primary']};
            font-size: {settings['font_size'] - 1}pt;
        }}
        
        .section {{
            margin-bottom: 20px;
        }}
        
        .section-title {{
            font-size: {settings['section_font_size']}pt;
            font-weight: bold;
            color: {colors['secondary']};
            border-bottom: 2px solid {colors['primary']};
            padding-bottom: 3px;
            margin-bottom: 10px;
            text-transform: uppercase;
        }}
        
        .entry {{
            margin-bottom: 15px;
        }}
        
        .entry-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 3px;
        }}
        
        .entry-title {{
            font-size: {settings['font_size'] + 1}pt;
            font-weight: bold;
            color: {colors['secondary']};
        }}
        
        .entry-date {{
            color: {colors['text']};
            opacity: 0.8;
        }}
        
        .entry-subtitle {{
            font-style: italic;
            color: {colors['text']};
            opacity: 0.9;
            margin-bottom: 5px;
        }}
        
        .entry-description {{
            margin-bottom: 5px;
        }}
        
        .entry-item {{
            margin-left: 15px;
            margin-bottom: 2px;
        }}
        
        .skills-category {{
            font-weight: bold;
            margin-bottom: 3px;
        }}
        
        .skills-content {{
            margin-left: 10px;
            margin-bottom: 8px;
        }}
        
        .urls a {{
            color: {colors['primary']};
            text-decoration: none;
        }}
        
        .urls a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
"""
        
        # Header section
        if cv_data.contact_info.has_content():
            html += '<div class="header">\n'
            
            if cv_data.contact_info.full_name:
                html += f'<div class="name">{self.escape_html(cv_data.contact_info.full_name)}</div>\n'
            
            if cv_data.contact_info.professional_title:
                html += f'<div class="title">{self.escape_html(cv_data.contact_info.professional_title)}</div>\n'
            
            contact_line = self.format_contact_line(cv_data)
            if contact_line:
                html += f'<div class="contact">{self.escape_html(contact_line)}</div>\n'
            
            urls = []
            if cv_data.contact_info.linkedin_url:
                urls.append(f'<a href="{cv_data.contact_info.linkedin_url}">LinkedIn</a>')
            if cv_data.contact_info.website_url:
                urls.append(f'<a href="{cv_data.contact_info.website_url}">Website</a>')
            if cv_data.contact_info.github_url:
                urls.append(f'<a href="{cv_data.contact_info.github_url}">GitHub</a>')
            
            if urls:
                html += f'<div class="urls">{" | ".join(urls)}</div>\n'
            
            html += '</div>\n'
        
        # Professional summary
        if cv_data.professional_summary.strip():
            html += '<div class="section">\n'
            html += '<div class="section-title">Professional Summary</div>\n'
            html += f'<div>{self.escape_html(cv_data.professional_summary)}</div>\n'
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
                        company_text += f" | {entry.location}"
                    html += f'<div class="entry-subtitle">{self.escape_html(company_text)}</div>\n'
                
                if entry.description:
                    html += f'<div class="entry-description">{self.escape_html(entry.description)}</div>\n'
                
                all_items = entry.responsibilities + entry.achievements
                for item in all_items:
                    html += f'<div class="entry-item">• {self.escape_html(item)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Education section
        if cv_data.education_entries:
            html += '<div class="section">\n'
            html += '<div class="section-title">Education</div>\n'
            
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
                        inst_text += f" | {entry.location}"
                    html += f'<div class="entry-subtitle">{self.escape_html(inst_text)}</div>\n'
                
                if entry.gpa:
                    html += f'<div>GPA: {self.escape_html(entry.gpa)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Skills section
        if cv_data.skills_data.has_content():
            html += '<div class="section">\n'
            html += '<div class="section-title">Skills</div>\n'
            
            if cv_data.skills_data.technical_skills:
                html += '<div class="skills-category">Technical:</div>\n'
                tech_skills = self.format_skills_list(cv_data.skills_data, "technical")
                html += f'<div class="skills-content">{self.escape_html(", ".join(tech_skills))}</div>\n'
            
            if cv_data.skills_data.soft_skills:
                html += '<div class="skills-category">Soft Skills:</div>\n'
                soft_skills = self.format_skills_list(cv_data.skills_data, "soft")
                html += f'<div class="skills-content">{self.escape_html(", ".join(soft_skills))}</div>\n'
            
            if cv_data.skills_data.languages:
                html += '<div class="skills-category">Languages:</div>\n'
                lang_skills = self.format_skills_list(cv_data.skills_data, "languages")
                html += f'<div class="skills-content">{self.escape_html(", ".join(lang_skills))}</div>\n'
            
            html += '</div>\n'
        
        # Projects section
        if cv_data.project_entries:
            html += '<div class="section">\n'
            html += '<div class="section-title">Projects</div>\n'
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                html += '<div class="entry">\n'
                
                if project.name:
                    html += f'<div class="entry-title">{self.escape_html(project.name)}</div>\n'
                
                if project.description:
                    html += f'<div class="entry-description">{self.escape_html(project.description)}</div>\n'
                
                if project.technologies:
                    tech_text = "Technologies: " + ", ".join(project.technologies)
                    html += f'<div class="entry-subtitle">{self.escape_html(tech_text)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        html += '</body>\n</html>'
        
        return html
    
    def generate_latex(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate LaTeX representation of the CV"""
        settings = self.merge_settings(settings)
        
        latex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.75in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage{xcolor}

% Define colors
\definecolor{primarycolor}{RGB}{52,152,219}
\definecolor{textcolor}{RGB}{44,62,80}

% Configure hyperref
\hypersetup{
    colorlinks=true,
    linkcolor=primarycolor,
    urlcolor=primarycolor
}

% Title formatting
\titleformat{\section}{\large\bfseries\color{textcolor}}{}{0em}{}[\titlerule]
\titlespacing*{\section}{0pt}{12pt}{6pt}

% Remove page numbers
\pagestyle{empty}

% Custom commands
\newcommand{\resumeItem}[1]{\item\small{#1}}
\newcommand{\resumeSubHeading}[4]{
  \vspace{-1pt}\item
    \begin{tabular*}{0.97\textwidth}[t]{l@{\extracolsep{\fill}}r}
      \textbf{#1} & #2 \\
      \textit{\small#3} & \textit{\small #4} \\
    \end{tabular*}\vspace{-5pt}
}

\begin{document}

"""
        
        # Header
        if cv_data.contact_info.has_content():
            latex += r"\begin{center}" + "\n"
            
            if cv_data.contact_info.full_name:
                latex += r"\textbf{\Large " + self.escape_latex(cv_data.contact_info.full_name.upper()) + "}\\\\\n"
            
            if cv_data.contact_info.professional_title:
                latex += r"\textit{" + self.escape_latex(cv_data.contact_info.professional_title) + "}\\\\\n"
            
            contact_parts = []
            if cv_data.contact_info.email:
                contact_parts.append(r"\href{mailto:" + cv_data.contact_info.email + "}{" + self.escape_latex(cv_data.contact_info.email) + "}")
            if cv_data.contact_info.phone:
                contact_parts.append(self.escape_latex(cv_data.contact_info.phone))
            if cv_data.contact_info.address:
                contact_parts.append(self.escape_latex(cv_data.contact_info.address))
            
            if contact_parts:
                latex += " | ".join(contact_parts) + "\\\\\n"
            
            url_parts = []
            if cv_data.contact_info.linkedin_url:
                url_parts.append(r"\href{" + cv_data.contact_info.linkedin_url + "}{LinkedIn}")
            if cv_data.contact_info.website_url:
                url_parts.append(r"\href{" + cv_data.contact_info.website_url + "}{Website}")
            if cv_data.contact_info.github_url:
                url_parts.append(r"\href{" + cv_data.contact_info.github_url + "}{GitHub}")
            
            if url_parts:
                latex += " | ".join(url_parts) + "\\\\\n"
            
            latex += r"\end{center}" + "\n\n"
        
        # Professional Summary
        if cv_data.professional_summary.strip():
            latex += r"\section{Professional Summary}" + "\n"
            latex += self.escape_latex(cv_data.professional_summary) + "\n\n"
        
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
                
                latex += f"  \\resumeSubHeading{{{job_title}}}{{{date_range}}}{{{company}}}{{{location}}}\n"
                
                if entry.description:
                    latex += f"    \\resumeItem{{{self.escape_latex(entry.description)}}}\n"
                
                all_items = entry.responsibilities + entry.achievements
                if all_items:
                    latex += r"    \begin{itemize}[leftmargin=*]" + "\n"
                    for item in all_items:
                        latex += f"      \\resumeItem{{{self.escape_latex(item)}}}\n"
                    latex += r"    \end{itemize}" + "\n"
            
            latex += r"\end{itemize}" + "\n\n"
        
        # Education
        if cv_data.education_entries:
            latex += r"\section{Education}" + "\n"
            latex += r"\begin{itemize}[leftmargin=*]" + "\n"
            
            for entry in cv_data.education_entries:
                if not entry.has_content():
                    continue
                
                degree = self.escape_latex(entry.degree) if entry.degree else ""
                if entry.field_of_study:
                    degree += f" in {self.escape_latex(entry.field_of_study)}"
                
                institution = self.escape_latex(entry.institution) if entry.institution else ""
                location = self.escape_latex(entry.location) if entry.location else ""
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                date_range = self.escape_latex(date_range) if date_range else ""
                
                latex += f"  \\resumeSubHeading{{{degree}}}{{{date_range}}}{{{institution}}}{{{location}}}\n"
                
                if entry.gpa:
                    latex += f"    \\resumeItem{{GPA: {self.escape_latex(entry.gpa)}}}\n"
            
            latex += r"\end{itemize}" + "\n\n"
        
        # Skills
        if cv_data.skills_data.has_content():
            latex += r"\section{Skills}" + "\n"
            
            if cv_data.skills_data.technical_skills:
                tech_skills = self.format_skills_list(cv_data.skills_data, "technical")
                latex += r"\textbf{Technical:} " + self.escape_latex(", ".join(tech_skills)) + "\\\\\n"
            
            if cv_data.skills_data.soft_skills:
                soft_skills = self.format_skills_list(cv_data.skills_data, "soft")
                latex += r"\textbf{Soft Skills:} " + self.escape_latex(", ".join(soft_skills)) + "\\\\\n"
            
            if cv_data.skills_data.languages:
                lang_skills = self.format_skills_list(cv_data.skills_data, "languages")
                latex += r"\textbf{Languages:} " + self.escape_latex(", ".join(lang_skills)) + "\\\\\n"
            
            latex += "\n"
        
        # Projects
        if cv_data.project_entries:
            latex += r"\section{Projects}" + "\n"
            latex += r"\begin{itemize}[leftmargin=*]" + "\n"
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                latex += r"  \item" + "\n"
                
                if project.name:
                    latex += f"    \\textbf{{{self.escape_latex(project.name)}}}\\\\\n"
                
                if project.description:
                    latex += f"    {self.escape_latex(project.description)}\\\\\n"
                
                if project.technologies:
                    tech_text = "Technologies: " + ", ".join(project.technologies)
                    latex += f"    \\textit{{{self.escape_latex(tech_text)}}}\\\\\n"
            
            latex += r"\end{itemize}" + "\n\n"
        
        latex += r"\end{document}"
        
        return latex
