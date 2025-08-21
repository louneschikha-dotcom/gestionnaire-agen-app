"""
Template manager for CV templates
"""

import logging
from typing import Dict, Any
from templates.minimal_template import MinimalTemplate
from templates.elegant_template import ElegantTemplate

logger = logging.getLogger(__name__)

class TemplateManager:
    """Manager for CV templates"""
    
    def __init__(self):
        self.templates = {
            'minimal': MinimalTemplate(),
            'elegant': ElegantTemplate(),
            'modern': MinimalTemplate(),  # Use minimal as fallback
            'classic': ElegantTemplate()  # Use elegant as fallback
        }
    
    def get_template(self, template_name: str):
        """Get template by name"""
        return self.templates.get(template_name, self.templates['minimal'])
    
    def get_available_templates(self) -> list:
        """Get list of available templates"""
        return list(self.templates.keys())
