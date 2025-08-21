"""
Base Template
Abstract base class for all CV templates
"""

import logging
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from PySide6.QtWidgets import QWidget

from models.cv_data import CVData

logger = logging.getLogger(__name__)

class BaseTemplate(ABC):
    """Abstract base class for CV templates"""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.default_settings = self.get_default_settings()
    
    @abstractmethod
    def get_default_settings(self) -> Dict[str, Any]:
        """
        Get default template settings
        
        Returns:
            Dictionary of default settings
        """
        pass
    
    @abstractmethod
    def generate_preview_widgets(self, cv_data: CVData, settings: Dict[str, Any] = None) -> List[QWidget]:
        """
        Generate preview widgets for the template
        
        Args:
            cv_data: CV data to render
            settings: Template settings
            
        Returns:
            List of QWidget objects for preview
        """
        pass
    
    @abstractmethod
    def generate_html(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """
        Generate HTML representation of the CV
        
        Args:
            cv_data: CV data to render
            settings: Template settings
            
        Returns:
            HTML string
        """
        pass
    
    @abstractmethod
    def generate_latex(self, cv_data: CVData, settings: Dict[str, Any] = None) -> str:
        """
        Generate LaTeX representation of the CV
        
        Args:
            cv_data: CV data to render
            settings: Template settings
            
        Returns:
            LaTeX string
        """
        pass
    
    def validate_cv_data(self, cv_data: CVData) -> List[str]:
        """
        Validate CV data for this template
        
        Args:
            cv_data: CV data to validate
            
        Returns:
            List of validation issues
        """
        issues = []
        
        # Basic validation
        if not cv_data.contact_info.full_name:
            issues.append("Full name is required")
        
        if not cv_data.contact_info.email:
            issues.append("Email address is required")
        
        # Template-specific validation can be added in subclasses
        return issues
    
    def get_supported_sections(self) -> List[str]:
        """
        Get list of sections supported by this template
        
        Returns:
            List of supported section names
        """
        return [
            'contact',
            'summary', 
            'experience',
            'education',
            'skills',
            'projects'
        ]
    
    def merge_settings(self, custom_settings: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Merge custom settings with defaults
        
        Args:
            custom_settings: Custom settings to merge
            
        Returns:
            Merged settings dictionary
        """
        settings = self.default_settings.copy()
        
        if custom_settings:
            settings.update(custom_settings)
        
        return settings
    
    def format_date_range(self, start_date: str, end_date: str, is_current: bool = False) -> str:
        """
        Format date range for display
        
        Args:
            start_date: Start date string
            end_date: End date string
            is_current: Whether this is a current position
            
        Returns:
            Formatted date range
        """
        if not start_date:
            return ""
        
        if is_current:
            return f"{start_date} - Present"
        elif end_date:
            return f"{start_date} - {end_date}"
        else:
            return start_date
    
    def format_contact_line(self, cv_data: CVData) -> str:
        """
        Format contact information into a single line
        
        Args:
            cv_data: CV data
            
        Returns:
            Formatted contact line
        """
        contact = cv_data.contact_info
        parts = []
        
        if contact.email:
            parts.append(contact.email)
        
        if contact.phone:
            parts.append(contact.phone)
        
        if contact.address:
            parts.append(contact.address)
        
        return " | ".join(parts)
    
    def format_skills_list(self, skills_data, category: str = None) -> List[str]:
        """
        Format skills into list
        
        Args:
            skills_data: Skills data object
            category: Specific category to format (technical, soft, languages)
            
        Returns:
            List of formatted skill strings
        """
        skills = []
        
        if category == "technical" or category is None:
            for skill in skills_data.technical_skills:
                skill_text = skill.name
                if skill.level:
                    skill_text += f" ({skill.level})"
                skills.append(skill_text)
        
        if category == "soft" or category is None:
            for skill in skills_data.soft_skills:
                skill_text = skill.name
                if skill.level:
                    skill_text += f" ({skill.level})"
                skills.append(skill_text)
        
        if category == "languages" or category is None:
            for skill in skills_data.languages:
                skill_text = skill.name
                if skill.level:
                    skill_text += f" - {skill.level}"
                skills.append(skill_text)
        
        return skills
    
    def truncate_text(self, text: str, max_length: int) -> str:
        """
        Truncate text to maximum length
        
        Args:
            text: Text to truncate
            max_length: Maximum length
            
        Returns:
            Truncated text
        """
        if len(text) <= max_length:
            return text
        
        return text[:max_length - 3] + "..."
    
    def get_theme_colors(self, settings: Dict[str, Any]) -> Dict[str, str]:
        """
        Get theme colors from settings
        
        Args:
            settings: Template settings
            
        Returns:
            Dictionary of theme colors
        """
        theme = settings.get('theme', 'blue')
        
        color_schemes = {
            'blue': {
                'primary': '#3498db',
                'secondary': '#2c3e50',
                'accent': '#e74c3c',
                'text': '#2c3e50',
                'light': '#ecf0f1'
            },
            'green': {
                'primary': '#27ae60',
                'secondary': '#2c3e50',
                'accent': '#e67e22',
                'text': '#2c3e50',
                'light': '#ecf0f1'
            },
            'purple': {
                'primary': '#9b59b6',
                'secondary': '#2c3e50',
                'accent': '#e74c3c',
                'text': '#2c3e50',
                'light': '#ecf0f1'
            },
            'orange': {
                'primary': '#e67e22',
                'secondary': '#2c3e50',
                'accent': '#27ae60',
                'text': '#2c3e50',
                'light': '#ecf0f1'
            }
        }
        
        return color_schemes.get(theme, color_schemes['blue'])
    
    def escape_html(self, text: str) -> str:
        """
        Escape HTML special characters
        
        Args:
            text: Text to escape
            
        Returns:
            HTML-escaped text
        """
        if not text:
            return ""
        
        return (text
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace('"', "&quot;")
                .replace("'", "&#x27;"))
    
    def escape_latex(self, text: str) -> str:
        """
        Escape LaTeX special characters
        
        Args:
            text: Text to escape
            
        Returns:
            LaTeX-escaped text
        """
        if not text:
            return ""
        
        # LaTeX special characters that need escaping
        latex_special = {
            '&': r'\&',
            '%': r'\%',
            '$': r'\$',
            '#': r'\#',
            '^': r'\textasciicircum{}',
            '_': r'\_',
            '{': r'\{',
            '}': r'\}',
            '~': r'\textasciitilde{}',
            '\\': r'\textbackslash{}'
        }
        
        result = text
        for char, replacement in latex_special.items():
            result = result.replace(char, replacement)
        
        return result
