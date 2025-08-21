"""
Creative Template
Bold and colorful CV template for creative fields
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

class CreativeTemplate(BaseTemplate):
    """Creative CV template with bold design elements"""
    
    def __init__(self):
        super().__init__(
            name="creative",
            description="Bold and colorful design for creative fields"
        )
    
    def get_default_settings(self) -> Dict[str, Any]:
        """Get default template settings"""
        return {
            'font_family': 'Roboto',
            'font_size': 11,
            'line_spacing': 1.3,
            'margin_top': 20,
            'margin_bottom': 20,
            'margin_left': 15,
            'margin_right': 15,
            'header_font_size': 28,
            'section_font_size': 16,
            'theme': 'rainbow',
            'use_color_blocks': True,
            'creative_layout': True,
            'show_personality': True
        }
    
    def generate_preview_widgets(self, cv_data: CVData, settings: Dict[str, Any] = None) -> List[QWidget]:
        """Generate preview widgets for the template"""
        settings = self.merge_settings(settings)
        widgets = []
        
        # Creative header
        if cv_data.contact_info.has_content():
            header_widget = self.create_creative_header_widget(cv_data, settings)
            widgets.append(header_widget)
        
        # Professional summary with creative styling
        if cv_data.professional_summary.strip():
            summary_widget = self.create_creative_summary_widget(cv_data, settings)
            widgets.append(summary_widget)
        
        # Experience with creative timeline
        if cv_data.experience_entries:
            experience_widget = self.create_creative_experience_widget(cv_data, settings)
            widgets.append(experience_widget)
        
        # Skills with creative visualization
        if cv_data.skills_data.has_content():
            skills_widget = self.create_creative_skills_widget(cv_data, settings)
            widgets.append(skills_widget)
        
        # Education with creative layout
        if cv_data.education_entries:
            education_widget = self.create_creative_education_widget(cv_data, settings)
            widgets.append(education_widget)
        
        # Projects showcase
        if cv_data.project_entries:
            projects_widget = self.create_creative_projects_widget(cv_data, settings)
            widgets.append(projects_widget)
        
        return widgets
    
    def create_creative_header_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create creative header with colorful design"""
        widget = QWidget()
        widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1,
                    stop: 0 #9b59b6, stop: 0.3 #e74c3c, stop: 0.6 #f39c12, stop: 1 #27ae60);
                border-radius: 15px;
                margin-bottom: 20px;
            }
        """)
        
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(10)
        
        contact = cv_data.contact_info
        
        # Name with creative styling
        if contact.full_name:
            name_label = QLabel(contact.full_name.upper())
            name_font = QFont(settings['font_family'], settings['header_font_size'])
            name_font.setBold(True)
            name_label.setFont(name_font)
            name_label.setAlignment(Qt.AlignCenter)
            name_label.setStyleSheet("""
                color: white; 
                text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
                letter-spacing: 3px;
                margin-bottom: 10px;
            """)
            layout.addWidget(name_label)
        
        # Professional title with creative background
        if contact.professional_title:
            title_frame = QFrame()
            title_frame.setStyleSheet("""
                QFrame {
                    background-color: rgba(255,255,255,0.9);
                    border-radius: 20px;
                    padding: 8px 20px;
                }
            """)
            
            title_layout = QHBoxLayout(title_frame)
            title_layout.setContentsMargins(15, 8, 15, 8)
            
            title_label = QLabel(contact.professional_title)
            title_font = QFont(settings['font_family'], settings['font_size'] + 3)
            title_font.setBold(True)
            title_label.setFont(title_font)
            title_label.setAlignment(Qt.AlignCenter)
            title_label.setStyleSheet("color: #2c3e50;")
            title_layout.addWidget(title_label)
            
            layout.addWidget(title_frame)
        
        # Contact information in colorful boxes
        if any([contact.email, contact.phone, contact.address]):
            contact_widget = QWidget()
            contact_layout = QHBoxLayout(contact_widget)
            contact_layout.setContentsMargins(0, 10, 0, 0)
            contact_layout.setSpacing(10)
            
            colors = ["#e74c3c", "#3498db", "#f39c12", "#27ae60"]
            contact_items = [
                ("✉", contact.email),
                ("📱", contact.phone),
                ("📍", contact.address),
                ("🔗", "Portfolio" if contact.website_url else "")
            ]
            
            for i, (icon, text) in enumerate(contact_items):
                if text:
                    item_frame = QFrame()
                    item_frame.setStyleSheet(f"""
                        QFrame {{
                            background-color: {colors[i % len(colors)]};
                            border-radius: 15px;
                            padding: 5px 10px;
                        }}
                    """)
                    
                    item_layout = QHBoxLayout(item_frame)
                    item_layout.setContentsMargins(8, 5, 8, 5)
                    item_layout.setSpacing(5)
                    
                    icon_label = QLabel(icon)
                    icon_label.setStyleSheet("color: white; font-size: 12pt;")
                    item_layout.addWidget(icon_label)
                    
                    text_label = QLabel(text[:25] + "..." if len(text) > 25 else text)
                    text_font = QFont(settings['font_family'], 9)
                    text_font.setBold(True)
                    text_label.setFont(text_font)
                    text_label.setStyleSheet("color: white;")
                    item_layout.addWidget(text_label)
                    
                    contact_layout.addWidget(item_frame)
            
            contact_layout.addStretch()
            layout.addWidget(contact_widget)
        
        return widget
    
    def create_creative_summary_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create creative summary section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(12)
        
        # Creative section title
        title_frame = QFrame()
        title_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 #e74c3c, stop: 1 #c0392b);
                border-radius: 0 25px 25px 0;
                margin-bottom: 10px;
            }
        """)
        
        title_layout = QHBoxLayout(title_frame)
        title_layout.setContentsMargins(20, 12, 20, 12)
        
        # Creative icon
        icon_label = QLabel("💡")
        icon_label.setStyleSheet("font-size: 18pt;")
        title_layout.addWidget(icon_label)
        
        title_label = QLabel("ABOUT ME")
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: white; letter-spacing: 2px;")
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        
        layout.addWidget(title_frame)
        
        # Summary content with creative styling
        content_frame = QFrame()
        content_frame.setStyleSheet("""
            QFrame {
                background-color: #fff5f5;
                border: 3px solid #e74c3c;
                border-radius: 15px;
                padding: 20px;
            }
        """)
        
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(15, 15, 15, 15)
        
        summary_label = QLabel(cv_data.professional_summary)
        summary_font = QFont(settings['font_family'], settings['font_size'] + 1)
        summary_label.setFont(summary_font)
        summary_label.setWordWrap(True)
        summary_label.setStyleSheet("""
            color: #2c3e50; 
            line-height: 1.6; 
            font-style: italic;
            font-weight: 500;
        """)
        content_layout.addWidget(summary_label)
        
        layout.addWidget(content_frame)
        
        return widget
    
    def create_creative_experience_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create creative experience section with timeline"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(15)
        
        # Creative section title
        title_frame = self.create_creative_section_title("🚀 EXPERIENCE", "#3498db", settings)
        layout.addWidget(title_frame)
        
        # Timeline layout
        timeline_widget = QWidget()
        timeline_layout = QVBoxLayout(timeline_widget)
        timeline_layout.setContentsMargins(20, 0, 0, 0)
        timeline_layout.setSpacing(20)
        
        colors = ["#e74c3c", "#3498db", "#f39c12", "#27ae60", "#9b59b6"]
        
        for i, entry in enumerate(cv_data.experience_entries):
            if not entry.has_content():
                continue
            
            color = colors[i % len(colors)]
            
            # Timeline entry
            entry_widget = QWidget()
            entry_layout = QHBoxLayout(entry_widget)
            entry_layout.setContentsMargins(0, 0, 0, 0)
            entry_layout.setSpacing(15)
            
            # Timeline dot
            dot_widget = QWidget()
            dot_widget.setFixedSize(20, 20)
            dot_widget.setStyleSheet(f"""
                QWidget {{
                    background-color: {color};
                    border: 3px solid white;
                    border-radius: 10px;
                    box-shadow: 0 0 10px rgba(0,0,0,0.3);
                }}
            """)
            entry_layout.addWidget(dot_widget)
            
            # Entry content
            content_frame = QFrame()
            content_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: white;
                    border: 2px solid {color};
                    border-radius: 12px;
                    margin-bottom: 10px;
                }}
            """)
            
            content_layout = QVBoxLayout(content_frame)
            content_layout.setContentsMargins(20, 15, 20, 15)
            content_layout.setSpacing(8)
            
            # Job title and date
            header_layout = QHBoxLayout()
            
            if entry.job_title:
                job_label = QLabel(entry.job_title)
                job_font = QFont(settings['font_family'], settings['font_size'] + 2)
                job_font.setBold(True)
                job_label.setFont(job_font)
                job_label.setStyleSheet(f"color: {color};")
                header_layout.addWidget(job_label)
            
            header_layout.addStretch()
            
            # Creative date badge
            date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
            if date_range:
                date_frame = QFrame()
                date_frame.setStyleSheet(f"""
                    QFrame {{
                        background-color: {color};
                        border-radius: 15px;
                        padding: 4px 12px;
                    }}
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
            
            content_layout.addLayout(header_layout)
            
            # Company with icon
            if entry.company_name:
                company_widget = QWidget()
                company_layout = QHBoxLayout(company_widget)
                company_layout.setContentsMargins(0, 0, 0, 0)
                company_layout.setSpacing(8)
                
                company_icon = QLabel("🏢")
                company_icon.setStyleSheet("font-size: 12pt;")
                company_layout.addWidget(company_icon)
                
                company_text = entry.company_name
                if entry.location:
                    company_text += f" • {entry.location}"
                
                company_label = QLabel(company_text)
                company_font = QFont(settings['font_family'], settings['font_size'])
                company_font.setItalic(True)
                company_label.setFont(company_font)
                company_label.setStyleSheet("color: #7f8c8d; font-weight: 500;")
                company_layout.addWidget(company_label)
                
                company_layout.addStretch()
                content_layout.addWidget(company_widget)
            
            # Description
            if entry.description:
                desc_label = QLabel(entry.description)
                desc_font = QFont(settings['font_family'], settings['font_size'])
                desc_label.setFont(desc_font)
                desc_label.setWordWrap(True)
                desc_label.setStyleSheet("color: #2c3e50; margin-top: 5px;")
                content_layout.addWidget(desc_label)
            
            # Achievements with creative bullets
            all_items = entry.responsibilities + entry.achievements
            if all_items:
                for item in all_items[:4]:  # Limit to 4 items for creative layout
                    item_widget = QWidget()
                    item_layout = QHBoxLayout(item_widget)
                    item_layout.setContentsMargins(0, 2, 0, 2)
                    item_layout.setSpacing(8)
                    
                    # Creative bullet
                    bullet_label = QLabel("🔸")
                    bullet_label.setStyleSheet("font-size: 10pt;")
                    item_layout.addWidget(bullet_label)
                    
                    item_label = QLabel(item)
                    item_font = QFont(settings['font_family'], settings['font_size'])
                    item_label.setFont(item_font)
                    item_label.setWordWrap(True)
                    item_label.setStyleSheet("color: #2c3e50;")
                    item_layout.addWidget(item_label)
                    
                    content_layout.addWidget(item_widget)
            
            entry_layout.addWidget(content_frame)
            timeline_layout.addWidget(entry_widget)
        
        layout.addWidget(timeline_widget)
        
        return widget
    
    def create_creative_skills_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create creative skills section with visual elements"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(15)
        
        # Creative section title
        title_frame = self.create_creative_section_title("⚡ SKILLS & EXPERTISE", "#f39c12", settings)
        layout.addWidget(title_frame)
        
        # Skills in creative grid layout
        skills_frame = QFrame()
        skills_frame.setStyleSheet("""
            QFrame {
                background-color: #fdf6e3;
                border: 2px solid #f39c12;
                border-radius: 15px;
                padding: 20px;
            }
        """)
        
        skills_layout = QVBoxLayout(skills_frame)
        skills_layout.setContentsMargins(15, 15, 15, 15)
        skills_layout.setSpacing(15)
        
        # Technical skills with creative tags
        if cv_data.skills_data.technical_skills:
            tech_label = QLabel("💻 Technical Skills")
            tech_font = QFont(settings['font_family'], settings['font_size'] + 1)
            tech_font.setBold(True)
            tech_label.setFont(tech_font)
            tech_label.setStyleSheet("color: #2c3e50; margin-bottom: 8px;")
            skills_layout.addWidget(tech_label)
            
            # Skills tags container
            tags_widget = QWidget()
            tags_layout = QHBoxLayout(tags_widget)
            tags_layout.setContentsMargins(0, 0, 0, 0)
            tags_layout.setSpacing(8)
            
            colors = ["#e74c3c", "#3498db", "#27ae60", "#9b59b6", "#f39c12"]
            
            for i, skill in enumerate(cv_data.skills_data.technical_skills[:10]):  # Limit to 10
                skill_tag = QLabel(skill.name)
                skill_tag.setStyleSheet(f"""
                    QLabel {{
                        background-color: {colors[i % len(colors)]};
                        color: white;
                        border-radius: 12px;
                        padding: 6px 12px;
                        font-size: 9pt;
                        font-weight: bold;
                        margin: 2px;
                    }}
                """)
                tags_layout.addWidget(skill_tag)
                
                # Wrap to new line after 5 skills
                if (i + 1) % 5 == 0:
                    tags_layout.addStretch()
                    skills_layout.addWidget(tags_widget)
                    tags_widget = QWidget()
                    tags_layout = QHBoxLayout(tags_widget)
                    tags_layout.setContentsMargins(0, 0, 0, 0)
                    tags_layout.setSpacing(8)
            
            tags_layout.addStretch()
            skills_layout.addWidget(tags_widget)
        
        # Soft skills with icons
        if cv_data.skills_data.soft_skills:
            soft_label = QLabel("🎭 Soft Skills")
            soft_font = QFont(settings['font_family'], settings['font_size'] + 1)
            soft_font.setBold(True)
            soft_label.setFont(soft_font)
            soft_label.setStyleSheet("color: #2c3e50; margin-top: 15px; margin-bottom: 8px;")
            skills_layout.addWidget(soft_label)
            
            soft_skills_text = " • ".join([skill.name for skill in cv_data.skills_data.soft_skills[:6]])
            soft_content = QLabel(soft_skills_text)
            soft_content_font = QFont(settings['font_family'], settings['font_size'])
            soft_content.setFont(soft_content_font)
            soft_content.setWordWrap(True)
            soft_content.setStyleSheet("color: #2c3e50; font-weight: 500;")
            skills_layout.addWidget(soft_content)
        
        # Languages with flags (emojis)
        if cv_data.skills_data.languages:
            lang_label = QLabel("🌍 Languages")
            lang_font = QFont(settings['font_family'], settings['font_size'] + 1)
            lang_font.setBold(True)
            lang_label.setFont(lang_font)
            lang_label.setStyleSheet("color: #2c3e50; margin-top: 15px; margin-bottom: 8px;")
            skills_layout.addWidget(lang_label)
            
            lang_widget = QWidget()
            lang_layout = QHBoxLayout(lang_widget)
            lang_layout.setContentsMargins(0, 0, 0, 0)
            lang_layout.setSpacing(15)
            
            for language in cv_data.skills_data.languages:
                lang_item = QWidget()
                lang_item_layout = QVBoxLayout(lang_item)
                lang_item_layout.setContentsMargins(0, 0, 0, 0)
                lang_item_layout.setSpacing(2)
                
                lang_name = QLabel(language.name)
                lang_name_font = QFont(settings['font_family'], settings['font_size'])
                lang_name_font.setBold(True)
                lang_name.setFont(lang_name_font)
                lang_name.setStyleSheet("color: #2c3e50;")
                lang_item_layout.addWidget(lang_name)
                
                if language.level:
                    lang_level = QLabel(language.level)
                    lang_level_font = QFont(settings['font_family'], settings['font_size'] - 1)
                    lang_level.setFont(lang_level_font)
                    lang_level.setStyleSheet("color: #7f8c8d; font-style: italic;")
                    lang_item_layout.addWidget(lang_level)
                
                lang_layout.addWidget(lang_item)
            
            lang_layout.addStretch()
            skills_layout.addWidget(lang_widget)
        
        layout.addWidget(skills_frame)
        
        return widget
    
    def create_creative_education_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create creative education section"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(12)
        
        # Creative section title
        title_frame = self.create_creative_section_title("🎓 EDUCATION", "#27ae60", settings)
        layout.addWidget(title_frame)
        
        # Education entries
        for entry in cv_data.education_entries:
            if not entry.has_content():
                continue
            
            entry_frame = QFrame()
            entry_frame.setStyleSheet("""
                QFrame {
                    background-color: #f0fff4;
                    border: 2px solid #27ae60;
                    border-radius: 12px;
                    margin-bottom: 10px;
                }
            """)
            
            entry_layout = QVBoxLayout(entry_frame)
            entry_layout.setContentsMargins(20, 15, 20, 15)
            entry_layout.setSpacing(8)
            
            # Degree and date
            header_layout = QHBoxLayout()
            
            if entry.degree:
                degree_widget = QWidget()
                degree_widget_layout = QHBoxLayout(degree_widget)
                degree_widget_layout.setContentsMargins(0, 0, 0, 0)
                degree_widget_layout.setSpacing(8)
                
                # Graduation cap icon
                cap_icon = QLabel("🎓")
                cap_icon.setStyleSheet("font-size: 14pt;")
                degree_widget_layout.addWidget(cap_icon)
                
                degree_text = entry.degree
                if entry.field_of_study:
                    degree_text += f" in {entry.field_of_study}"
                
                degree_label = QLabel(degree_text)
                degree_font = QFont(settings['font_family'], settings['font_size'] + 1)
                degree_font.setBold(True)
                degree_label.setFont(degree_font)
                degree_label.setStyleSheet("color: #27ae60;")
                degree_widget_layout.addWidget(degree_label)
                
                header_layout.addWidget(degree_widget)
            
            header_layout.addStretch()
            
            # Date badge
            date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
            if date_range:
                date_frame = QFrame()
                date_frame.setStyleSheet("""
                    QFrame {
                        background-color: #27ae60;
                        border-radius: 15px;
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
            
            # Institution
            if entry.institution:
                inst_widget = QWidget()
                inst_layout = QHBoxLayout(inst_widget)
                inst_layout.setContentsMargins(0, 0, 0, 0)
                inst_layout.setSpacing(8)
                
                school_icon = QLabel("🏫")
                school_icon.setStyleSheet("font-size: 12pt;")
                inst_layout.addWidget(school_icon)
                
                inst_text = entry.institution
                if entry.location:
                    inst_text += f" • {entry.location}"
                
                inst_label = QLabel(inst_text)
                inst_font = QFont(settings['font_family'], settings['font_size'])
                inst_font.setItalic(True)
                inst_label.setFont(inst_font)
                inst_label.setStyleSheet("color: #7f8c8d; font-weight: 500;")
                inst_layout.addWidget(inst_label)
                
                inst_layout.addStretch()
                entry_layout.addWidget(inst_widget)
            
            # GPA with star icon
            if entry.gpa:
                gpa_widget = QWidget()
                gpa_layout = QHBoxLayout(gpa_widget)
                gpa_layout.setContentsMargins(0, 0, 0, 0)
                gpa_layout.setSpacing(8)
                
                star_icon = QLabel("⭐")
                star_icon.setStyleSheet("font-size: 12pt;")
                gpa_layout.addWidget(star_icon)
                
                gpa_label = QLabel(f"GPA: {entry.gpa}")
                gpa_font = QFont(settings['font_family'], settings['font_size'])
                gpa_font.setBold(True)
                gpa_label.setFont(gpa_font)
                gpa_label.setStyleSheet("color: #f39c12;")
                gpa_layout.addWidget(gpa_label)
                
                gpa_layout.addStretch()
                entry_layout.addWidget(gpa_widget)
            
            layout.addWidget(entry_frame)
        
        return widget
    
    def create_creative_projects_widget(self, cv_data: CVData, settings: Dict[str, Any]) -> QWidget:
        """Create creative projects showcase"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(15)
        
        # Creative section title
        title_frame = self.create_creative_section_title("🚀 PROJECT SHOWCASE", "#9b59b6", settings)
        layout.addWidget(title_frame)
        
        # Projects grid
        projects_frame = QFrame()
        projects_frame.setStyleSheet("""
            QFrame {
                background-color: #faf5ff;
                border: 2px solid #9b59b6;
                border-radius: 15px;
                padding: 20px;
            }
        """)
        
        projects_layout = QVBoxLayout(projects_frame)
        projects_layout.setContentsMargins(15, 15, 15, 15)
        projects_layout.setSpacing(15)
        
        colors = ["#e74c3c", "#3498db", "#f39c12", "#27ae60"]
        
        for i, project in enumerate(cv_data.project_entries):
            if not project.has_content():
                continue
            
            color = colors[i % len(colors)]
            
            project_card = QFrame()
            project_card.setStyleSheet(f"""
                QFrame {{
                    background-color: white;
                    border: 2px solid {color};
                    border-radius: 12px;
                    margin-bottom: 10px;
                }}
            """)
            
            card_layout = QVBoxLayout(project_card)
            card_layout.setContentsMargins(20, 15, 20, 15)
            card_layout.setSpacing(8)
            
            # Project name with icon
            if project.name:
                name_widget = QWidget()
                name_layout = QHBoxLayout(name_widget)
                name_layout.setContentsMargins(0, 0, 0, 0)
                name_layout.setSpacing(10)
                
                project_icon = QLabel("🎨")
                project_icon.setStyleSheet("font-size: 16pt;")
                name_layout.addWidget(project_icon)
                
                name_label = QLabel(project.name)
                name_font = QFont(settings['font_family'], settings['font_size'] + 2)
                name_font.setBold(True)
                name_label.setFont(name_font)
                name_label.setStyleSheet(f"color: {color};")
                name_layout.addWidget(name_label)
                
                name_layout.addStretch()
                card_layout.addWidget(name_widget)
            
            # Description
            if project.description:
                desc_label = QLabel(project.description)
                desc_font = QFont(settings['font_family'], settings['font_size'])
                desc_label.setFont(desc_font)
                desc_label.setWordWrap(True)
                desc_label.setStyleSheet("color: #2c3e50; line-height: 1.4;")
                card_layout.addWidget(desc_label)
            
            # Technologies with creative badges
            if project.technologies:
                tech_widget = QWidget()
                tech_layout = QHBoxLayout(tech_widget)
                tech_layout.setContentsMargins(0, 5, 0, 0)
                tech_layout.setSpacing(5)
                
                tech_icon = QLabel("🛠️")
                tech_icon.setStyleSheet("font-size: 12pt;")
                tech_layout.addWidget(tech_icon)
                
                for tech in project.technologies[:6]:  # Limit to 6 technologies
                    tech_badge = QLabel(tech)
                    tech_badge.setStyleSheet(f"""
                        QLabel {{
                            background-color: {color};
                            color: white;
                            border-radius: 10px;
                            padding: 3px 8px;
                            font-size: 8pt;
                            font-weight: bold;
                            margin-right: 3px;
                        }}
                    """)
                    tech_layout.addWidget(tech_badge)
                
                tech_layout.addStretch()
                card_layout.addWidget(tech_widget)
            
            projects_layout.addWidget(project_card)
        
        layout.addWidget(projects_frame)
        
        return widget
    
    def create_creative_section_title(self, title: str, color: str, settings: Dict[str, Any]) -> QFrame:
        """Create creative section title with gradient background"""
        title_frame = QFrame()
        title_frame.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 {color}, stop: 1 {color}AA);
                border-radius: 0 25px 25px 0;
                margin-bottom: 10px;
            }}
        """)
        
        title_layout = QHBoxLayout(title_frame)
        title_layout.setContentsMargins(20, 12, 20, 12)
        
        title_label = QLabel(title)
        title_font = QFont(settings['font_family'], settings['section_font_size'])
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: white; letter-spacing: 2px;")
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        
        return title_frame
    
    def generate_html(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate HTML representation of the creative template"""
        settings = self.merge_settings(settings)
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.escape_html(cv_data.contact_info.full_name)} - Creative CV</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap');
        
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Roboto', sans-serif;
            font-size: {settings['font_size']}pt;
            line-height: {settings['line_spacing']};
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background-color: white;
            box-shadow: 0 20px 40px rgba(0,0,0,0.2);
            border-radius: 20px;
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(45deg, #9b59b6, #e74c3c, #f39c12, #27ae60);
            background-size: 400% 400%;
            animation: gradientShift 6s ease infinite;
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}
        
        @keyframes gradientShift {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}
        
        .name {{
            font-size: {settings['header_font_size']}pt;
            font-weight: 700;
            margin-bottom: 15px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
            letter-spacing: 3px;
            text-transform: uppercase;
        }}
        
        .title {{
            background-color: rgba(255,255,255,0.9);
            color: #2c3e50;
            padding: 10px 25px;
            border-radius: 25px;
            font-size: {settings['font_size'] + 3}pt;
            font-weight: 700;
            margin-bottom: 20px;
            display: inline-block;
        }}
        
        .contact-info {{
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 10px;
        }}
        
        .contact-item {{
            background-color: rgba(255,255,255,0.2);
            padding: 8px 15px;
            border-radius: 20px;
            font-weight: 700;
            backdrop-filter: blur(10px);
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .section {{
            margin-bottom: 35px;
        }}
        
        .section-title {{
            background: linear-gradient(90deg, var(--section-color), var(--section-color-light));
            color: white;
            padding: 15px 25px;
            border-radius: 0 30px 30px 0;
            font-size: {settings['section_font_size']}pt;
            font-weight: 700;
            margin-bottom: 20px;
            letter-spacing: 2px;
            text-transform: uppercase;
        }}
        
        .summary-section {{ --section-color: #e74c3c; --section-color-light: #c0392b; }}
        .experience-section {{ --section-color: #3498db; --section-color-light: #2980b9; }}
        .skills-section {{ --section-color: #f39c12; --section-color-light: #e67e22; }}
        .education-section {{ --section-color: #27ae60; --section-color-light: #229954; }}
        .projects-section {{ --section-color: #9b59b6; --section-color-light: #8e44ad; }}
        
        .summary-box {{
            background: linear-gradient(135deg, #fff5f5, #ffe8e8);
            border: 3px solid #e74c3c;
            border-radius: 20px;
            padding: 25px;
            font-style: italic;
            font-weight: 500;
            line-height: 1.6;
            color: #2c3e50;
        }}
        
        .timeline {{
            position: relative;
            padding-left: 30px;
        }}
        
        .timeline::before {{
            content: '';
            position: absolute;
            left: 10px;
            top: 0;
            bottom: 0;
            width: 4px;
            background: linear-gradient(to bottom, #e74c3c, #3498db, #f39c12, #27ae60);
            border-radius: 2px;
        }}
        
        .timeline-item {{
            position: relative;
            margin-bottom: 30px;
            background: white;
            border: 2px solid var(--item-color);
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .timeline-item::before {{
            content: '';
            position: absolute;
            left: -20px;
            top: 20px;
            width: 16px;
            height: 16px;
            background-color: var(--item-color);
            border: 4px solid white;
            border-radius: 50%;
            box-shadow: 0 0 10px rgba(0,0,0,0.3);
        }}
        
        .timeline-item:nth-child(1) {{ --item-color: #e74c3c; }}
        .timeline-item:nth-child(2) {{ --item-color: #3498db; }}
        .timeline-item:nth-child(3) {{ --item-color: #f39c12; }}
        .timeline-item:nth-child(4) {{ --item-color: #27ae60; }}
        .timeline-item:nth-child(5) {{ --item-color: #9b59b6; }}
        
        .item-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }}
        
        .item-title {{
            font-size: {settings['font_size'] + 2}pt;
            font-weight: 700;
            color: var(--item-color);
        }}
        
        .item-date {{
            background-color: var(--item-color);
            color: white;
            padding: 6px 15px;
            border-radius: 20px;
            font-size: {settings['font_size'] - 1}pt;
            font-weight: 700;
        }}
        
        .item-subtitle {{
            color: #7f8c8d;
            font-style: italic;
            font-weight: 500;
            margin-bottom: 10px;
        }}
        
        .skills-grid {{
            background: linear-gradient(135deg, #fdf6e3, #f7e8d0);
            border: 3px solid #f39c12;
            border-radius: 20px;
            padding: 25px;
        }}
        
        .skills-category {{
            margin-bottom: 20px;
        }}
        
        .skills-category-title {{
            font-size: {settings['font_size'] + 1}pt;
            font-weight: 700;
            color: #2c3e50;
            margin-bottom: 10px;
        }}
        
        .skill-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }}
        
        .skill-tag {{
            background: linear-gradient(45deg, var(--tag-color), var(--tag-color-light));
            color: white;
            padding: 8px 15px;
            border-radius: 15px;
            font-size: 9pt;
            font-weight: 700;
            box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        }}
        
        .skill-tag:nth-child(5n+1) {{ --tag-color: #e74c3c; --tag-color-light: #c0392b; }}
        .skill-tag:nth-child(5n+2) {{ --tag-color: #3498db; --tag-color-light: #2980b9; }}
        .skill-tag:nth-child(5n+3) {{ --tag-color: #27ae60; --tag-color-light: #229954; }}
        .skill-tag:nth-child(5n+4) {{ --tag-color: #9b59b6; --tag-color-light: #8e44ad; }}
        .skill-tag:nth-child(5n+5) {{ --tag-color: #f39c12; --tag-color-light: #e67e22; }}
        
        .projects-showcase {{
            background: linear-gradient(135deg, #faf5ff, #f0e8ff);
            border: 3px solid #9b59b6;
            border-radius: 20px;
            padding: 25px;
        }}
        
        .project-card {{
            background: white;
            border: 2px solid var(--card-color);
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 15px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .project-card:nth-child(1) {{ --card-color: #e74c3c; }}
        .project-card:nth-child(2) {{ --card-color: #3498db; }}
        .project-card:nth-child(3) {{ --card-color: #f39c12; }}
        .project-card:nth-child(4) {{ --card-color: #27ae60; }}
        
        .project-title {{
            font-size: {settings['font_size'] + 2}pt;
            font-weight: 700;
            color: var(--card-color);
            margin-bottom: 10px;
        }}
        
        .tech-badges {{
            display: flex;
            flex-wrap: wrap;
            gap: 5px;
            margin-top: 10px;
        }}
        
        .tech-badge {{
            background-color: var(--card-color);
            color: white;
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 8pt;
            font-weight: 700;
        }}
        
        .pulse {{
            animation: pulse 2s infinite;
        }}
        
        @keyframes pulse {{
            0% {{ box-shadow: 0 0 0 0 rgba(52, 152, 219, 0.7); }}
            70% {{ box-shadow: 0 0 0 10px rgba(52, 152, 219, 0); }}
            100% {{ box-shadow: 0 0 0 0 rgba(52, 152, 219, 0); }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
"""
        
        # Header content
        if cv_data.contact_info.has_content():
            if cv_data.contact_info.full_name:
                html += f'<div class="name">{self.escape_html(cv_data.contact_info.full_name)}</div>\n'
            
            if cv_data.contact_info.professional_title:
                html += f'<div class="title">{self.escape_html(cv_data.contact_info.professional_title)}</div>\n'
            
            html += '<div class="contact-info">\n'
            
            contact_items = [
                cv_data.contact_info.email,
                cv_data.contact_info.phone,
                cv_data.contact_info.address
            ]
            
            for item in contact_items:
                if item:
                    html += f'<div class="contact-item">{self.escape_html(item)}</div>\n'
            
            html += '</div>\n'
        
        html += '</div>\n'  # Close header
        
        html += '<div class="content">\n'
        
        # Professional summary
        if cv_data.professional_summary.strip():
            html += '<div class="section summary-section">\n'
            html += '<div class="section-title">💡 About Me</div>\n'
            html += f'<div class="summary-box">{self.escape_html(cv_data.professional_summary)}</div>\n'
            html += '</div>\n'
        
        # Experience section
        if cv_data.experience_entries:
            html += '<div class="section experience-section">\n'
            html += '<div class="section-title">🚀 Experience</div>\n'
            html += '<div class="timeline">\n'
            
            for entry in cv_data.experience_entries:
                if not entry.has_content():
                    continue
                
                html += '<div class="timeline-item">\n'
                html += '<div class="item-header">\n'
                
                if entry.job_title:
                    html += f'<div class="item-title">{self.escape_html(entry.job_title)}</div>\n'
                
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                if date_range:
                    html += f'<div class="item-date">{self.escape_html(date_range)}</div>\n'
                
                html += '</div>\n'
                
                if entry.company_name:
                    company_text = entry.company_name
                    if entry.location:
                        company_text += f" • {entry.location}"
                    html += f'<div class="item-subtitle">🏢 {self.escape_html(company_text)}</div>\n'
                
                if entry.description:
                    html += f'<div>{self.escape_html(entry.description)}</div>\n'
                
                all_items = entry.responsibilities + entry.achievements
                if all_items:
                    html += '<ul style="margin-top: 10px; padding-left: 20px;">\n'
                    for item in all_items[:4]:  # Limit to 4 items
                        html += f'<li style="margin-bottom: 5px;">{self.escape_html(item)}</li>\n'
                    html += '</ul>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'  # Close timeline
            html += '</div>\n'  # Close section
        
        # Skills section
        if cv_data.skills_data.has_content():
            html += '<div class="section skills-section">\n'
            html += '<div class="section-title">⚡ Skills & Expertise</div>\n'
            html += '<div class="skills-grid">\n'
            
            if cv_data.skills_data.technical_skills:
                html += '<div class="skills-category">\n'
                html += '<div class="skills-category-title">💻 Technical Skills</div>\n'
                html += '<div class="skill-tags">\n'
                
                for skill in cv_data.skills_data.technical_skills[:10]:  # Limit to 10
                    html += f'<span class="skill-tag">{self.escape_html(skill.name)}</span>\n'
                
                html += '</div>\n'
                html += '</div>\n'
            
            if cv_data.skills_data.soft_skills:
                html += '<div class="skills-category">\n'
                html += '<div class="skills-category-title">🎭 Soft Skills</div>\n'
                soft_skills_text = " • ".join([skill.name for skill in cv_data.skills_data.soft_skills[:6]])
                html += f'<div style="font-weight: 500; color: #2c3e50;">{self.escape_html(soft_skills_text)}</div>\n'
                html += '</div>\n'
            
            if cv_data.skills_data.languages:
                html += '<div class="skills-category">\n'
                html += '<div class="skills-category-title">🌍 Languages</div>\n'
                
                for language in cv_data.skills_data.languages:
                    lang_text = language.name
                    if language.level:
                        lang_text += f" - {language.level}"
                    html += f'<div style="margin-bottom: 5px; font-weight: 500; color: #2c3e50;">{self.escape_html(lang_text)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'  # Close skills-grid
            html += '</div>\n'  # Close section
        
        # Education section
        if cv_data.education_entries:
            html += '<div class="section education-section">\n'
            html += '<div class="section-title">🎓 Education</div>\n'
            
            for entry in cv_data.education_entries:
                if not entry.has_content():
                    continue
                
                html += '<div class="timeline-item" style="--item-color: #27ae60;">\n'
                html += '<div class="item-header">\n'
                
                if entry.degree:
                    degree_text = entry.degree
                    if entry.field_of_study:
                        degree_text += f" in {entry.field_of_study}"
                    html += f'<div class="item-title">🎓 {self.escape_html(degree_text)}</div>\n'
                
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                if date_range:
                    html += f'<div class="item-date">{self.escape_html(date_range)}</div>\n'
                
                html += '</div>\n'
                
                if entry.institution:
                    inst_text = entry.institution
                    if entry.location:
                        inst_text += f" • {entry.location}"
                    html += f'<div class="item-subtitle">🏫 {self.escape_html(inst_text)}</div>\n'
                
                if entry.gpa:
                    html += f'<div style="color: #f39c12; font-weight: 700;">⭐ GPA: {self.escape_html(entry.gpa)}</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'
        
        # Projects section
        if cv_data.project_entries:
            html += '<div class="section projects-section">\n'
            html += '<div class="section-title">🚀 Project Showcase</div>\n'
            html += '<div class="projects-showcase">\n'
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                html += '<div class="project-card">\n'
                
                if project.name:
                    html += f'<div class="project-title">🎨 {self.escape_html(project.name)}</div>\n'
                
                if project.description:
                    html += f'<div style="margin-bottom: 10px; line-height: 1.4;">{self.escape_html(project.description)}</div>\n'
                
                if project.technologies:
                    html += '<div class="tech-badges">\n'
                    for tech in project.technologies[:6]:  # Limit to 6 technologies
                        html += f'<span class="tech-badge">{self.escape_html(tech)}</span>\n'
                    html += '</div>\n'
                
                html += '</div>\n'
            
            html += '</div>\n'  # Close projects-showcase
            html += '</div>\n'  # Close section
        
        html += '</div>\n'  # Close content
        html += '</div>\n'  # Close container
        html += '</body>\n</html>'
        
        return html
    
    def generate_latex(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """Generate LaTeX representation of the creative template"""
        settings = self.merge_settings(settings)
        
        latex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[margin=0.5in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage{xcolor}
\usepackage{tcolorbox}
\usepackage{fontawesome}
\usepackage{tikz}

% Define creative colors
\definecolor{primarycolor}{RGB}{155,89,182}
\definecolor{secondarycolor}{RGB}{231,76,60}
\definecolor{accentcolor}{RGB}{243,156,18}
\definecolor{successcolor}{RGB}{39,174,96}

% Configure hyperref
\hypersetup{
    colorlinks=true,
    linkcolor=primarycolor,
    urlcolor=primarycolor
}

% Custom section formatting
\titleformat{\section}{\Large\bfseries\color{white}}{}{0em}{}
\titlespacing*{\section}{0pt}{15pt}{8pt}

% Remove page numbers
\pagestyle{empty}

% Creative header box
\newtcolorbox{headerbox}{
    enhanced,
    colback=primarycolor,
    colframe=primarycolor,
    arc=15pt,
    boxrule=0pt,
    drop shadow
}

% Creative section box
\newtcolorbox{sectionbox}[1][]{
    enhanced,
    colback=white,
    colframe=#1,
    arc=10pt,
    boxrule=2pt,
    drop shadow,
    #1
}

\begin{document}

% Creative header
\begin{headerbox}
\begin{center}
"""
        
        # Header content
        if cv_data.contact_info.has_content():
            if cv_data.contact_info.full_name:
                latex += r"\textbf{\Huge\color{white} " + self.escape_latex(cv_data.contact_info.full_name.upper()) + "}\\\\\n"
            
            if cv_data.contact_info.professional_title:
                latex += r"\vspace{10pt}" + "\n"
                latex += r"\colorbox{white}{\textcolor{primarycolor}{\textbf{\Large " + self.escape_latex(cv_data.contact_info.professional_title) + "}}}\\\\\n"
            
            latex += r"\vspace{15pt}" + "\n"
            
            # Contact information
            contact_items = []
            if cv_data.contact_info.email:
                contact_items.append(r"\colorbox{secondarycolor}{\textcolor{white}{\textbf{\faEnvelope\ " + self.escape_latex(cv_data.contact_info.email) + "}}}")
            if cv_data.contact_info.phone:
                contact_items.append(r"\colorbox{accentcolor}{\textcolor{white}{\textbf{\faPhone\ " + self.escape_latex(cv_data.contact_info.phone) + "}}}")
            if cv_data.contact_info.address:
                contact_items.append(r"\colorbox{successcolor}{\textcolor{white}{\textbf{\faMapMarker\ " + self.escape_latex(cv_data.contact_info.address) + "}}}")
            
            if contact_items:
                latex += " ".join(contact_items) + "\\\\\n"
        
        latex += r"\end{center}" + "\n"
        latex += r"\end{headerbox}" + "\n\n"
        
        # Professional Summary
        if cv_data.professional_summary.strip():
            latex += r"\begin{sectionbox}[colframe=secondarycolor]" + "\n"
            latex += r"\section*{\colorbox{secondarycolor}{\faLightbulbO\ ABOUT ME}}" + "\n"
            latex += r"\textit{" + self.escape_latex(cv_data.professional_summary) + "}\n"
            latex += r"\end{sectionbox}" + "\n\n"
        
        # Experience
        if cv_data.experience_entries:
            latex += r"\begin{sectionbox}[colframe=primarycolor]" + "\n"
            latex += r"\section*{\colorbox{primarycolor}{\faRocket\ EXPERIENCE}}" + "\n"
            
            colors = ["secondarycolor", "primarycolor", "accentcolor", "successcolor"]
            
            for i, entry in enumerate(cv_data.experience_entries):
                if not entry.has_content():
                    continue
                
                color = colors[i % len(colors)]
                
                job_title = self.escape_latex(entry.job_title) if entry.job_title else ""
                company = self.escape_latex(entry.company_name) if entry.company_name else ""
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                date_range = self.escape_latex(date_range) if date_range else ""
                
                latex += f"\\textbf{{\\color{{{color}}}{job_title}}} \\hfill \\colorbox{{{color}}}{{\\textcolor{{white}}{{\\textbf{{{date_range}}}}}}}\\\\\n"
                latex += f"\\textit{{\\faBuilding\\ {company}}}\\\\\n"
                
                if entry.description:
                    latex += self.escape_latex(entry.description) + "\\\\\n"
                
                all_items = entry.responsibilities + entry.achievements
                if all_items:
                    latex += r"\begin{itemize}[leftmargin=15pt]" + "\n"
                    for item in all_items[:3]:  # Limit to 3 items
                        latex += f"  \\item {self.escape_latex(item)}\n"
                    latex += r"\end{itemize}" + "\n"
                
                latex += r"\vspace{10pt}" + "\n"
            
            latex += r"\end{sectionbox}" + "\n\n"
        
        # Skills
        if cv_data.skills_data.has_content():
            latex += r"\begin{sectionbox}[colframe=accentcolor]" + "\n"
            latex += r"\section*{\colorbox{accentcolor}{\faLightning\ SKILLS \& EXPERTISE}}" + "\n"
            
            if cv_data.skills_data.technical_skills:
                latex += r"\textbf{\faDesktop\ Technical Skills:}\\" + "\n"
                skills_text = ", ".join([skill.name for skill in cv_data.skills_data.technical_skills[:8]])
                latex += self.escape_latex(skills_text) + "\\\\\n"
                latex += r"\vspace{5pt}" + "\n"
            
            if cv_data.skills_data.soft_skills:
                latex += r"\textbf{\faUsers\ Soft Skills:}\\" + "\n"
                skills_text = ", ".join([skill.name for skill in cv_data.skills_data.soft_skills[:6]])
                latex += self.escape_latex(skills_text) + "\\\\\n"
                latex += r"\vspace{5pt}" + "\n"
            
            if cv_data.skills_data.languages:
                latex += r"\textbf{\faGlobe\ Languages:}\\" + "\n"
                for language in cv_data.skills_data.languages:
                    lang_text = language.name
                    if language.level:
                        lang_text += f" - {language.level}"
                    latex += self.escape_latex(lang_text) + r"\\" + "\n"
            
            latex += r"\end{sectionbox}" + "\n\n"
        
        # Education
        if cv_data.education_entries:
            latex += r"\begin{sectionbox}[colframe=successcolor]" + "\n"
            latex += r"\section*{\colorbox{successcolor}{\faGraduationCap\ EDUCATION}}" + "\n"
            
            for entry in cv_data.education_entries:
                if not entry.has_content():
                    continue
                
                degree = self.escape_latex(entry.degree) if entry.degree else ""
                if entry.field_of_study:
                    degree += f" in {self.escape_latex(entry.field_of_study)}"
                
                institution = self.escape_latex(entry.institution) if entry.institution else ""
                date_range = self.format_date_range(entry.start_date, entry.end_date, entry.is_current)
                date_range = self.escape_latex(date_range) if date_range else ""
                
                latex += f"\\textbf{{\\color{{successcolor}}{degree}}} \\hfill \\colorbox{{successcolor}}{{\\textcolor{{white}}{{\\textbf{{{date_range}}}}}}}\\\\\n"
                latex += f"\\textit{{\\faUniversity\\ {institution}}}\\\\\n"
                
                if entry.gpa:
                    latex += f"\\textbf{{\\faStar\\ GPA: {self.escape_latex(entry.gpa)}}}\\\\\n"
                
                latex += r"\vspace{8pt}" + "\n"
            
            latex += r"\end{sectionbox}" + "\n\n"
        
        # Projects
        if cv_data.project_entries:
            latex += r"\begin{sectionbox}[colframe=primarycolor]" + "\n"
            latex += r"\section*{\colorbox{primarycolor}{\faPaintBrush\ PROJECT SHOWCASE}}" + "\n"
            
            for project in cv_data.project_entries:
                if not project.has_content():
                    continue
                
                if project.name:
                    latex += f"\\textbf{{\\color{{primarycolor}}\\faCode\\ {self.escape_latex(project.name)}}}\\\\\n"
                
                if project.description:
                    latex += self.escape_latex(project.description) + "\\\\\n"
                
                if project.technologies:
                    tech_text = "Technologies: " + ", ".join(project.technologies[:5])
                    latex += f"\\textit{{\\faWrench\\ {self.escape_latex(tech_text)}}}\\\\\n"
                
                latex += r"\vspace{8pt}" + "\n"
            
            latex += r"\end{sectionbox}" + "\n"
        
        latex += r"\end{document}"
        
        return latex
