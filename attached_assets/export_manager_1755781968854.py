"""
Export management for PDF and DOCX generation
"""

import logging
import os
from typing import Dict, Any
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import black, blue, grey
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

from models.cv_data import CVData
from templates.template_manager import TemplateManager

logger = logging.getLogger(__name__)

class ExportManager:
    """Manager for exporting CVs to various formats"""
    
    def __init__(self):
        self.template_manager = TemplateManager()
    
    def export_pdf(self, cv_data: CVData, file_path: str, template_name: str = "minimal", settings: Dict[str, Any] = None):
        """Export CV to PDF format"""
        try:
            # Get template
            template = self.template_manager.get_template(template_name)
            
            # Create PDF document
            doc = SimpleDocTemplate(
                file_path,
                pagesize=A4,
                rightMargin=settings.get('margins', 20) * 2.83,  # Convert pt to points
                leftMargin=settings.get('margins', 20) * 2.83,
                topMargin=settings.get('margins', 20) * 2.83,
                bottomMargin=settings.get('margins', 20) * 2.83
            )
            
            # Generate content
            content = self.generate_pdf_content(cv_data, template_name, settings)
            
            # Build PDF
            doc.build(content)
            
            logger.info(f"PDF exported successfully: {file_path}")
            
        except Exception as e:
            logger.error(f"PDF export failed: {e}")
            raise
    
    def generate_pdf_content(self, cv_data: CVData, template_name: str, settings: Dict[str, Any]):
        """Generate PDF content elements"""
        content = []
        styles = getSampleStyleSheet()
        
        # Create custom styles
        accent_color = settings.get('accent_color', '#3498db')
        font_size = settings.get('font_size', 12)
        
        # Header style
        header_style = ParagraphStyle(
            'CustomHeader',
            parent=styles['Heading1'],
            fontSize=font_size + 4,
            textColor=self.hex_to_color(accent_color),
            spaceAfter=12
        )
        
        # Section title style
        section_style = ParagraphStyle(
            'SectionTitle',
            parent=styles['Heading2'],
            fontSize=font_size + 2,
            textColor=self.hex_to_color(accent_color),
            borderWidth=1,
            borderColor=self.hex_to_color(accent_color),
            borderPadding=5,
            spaceBefore=12,
            spaceAfter=6
        )
        
        # Body style
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['Normal'],
            fontSize=font_size,
            spaceAfter=6,
            leftIndent=0
        )
        
        # Contact information
        if cv_data.contact:
            contact_text = self.format_contact_info(cv_data.contact)
            content.append(Paragraph(contact_text, header_style))
            content.append(Spacer(1, 0.2 * inch))
        
        # Summary
        if cv_data.summary:
            content.append(Paragraph("PROFESSIONAL SUMMARY", section_style))
            content.append(Paragraph(cv_data.summary, body_style))
            content.append(Spacer(1, 0.15 * inch))
        
        # Experience
        if cv_data.experience:
            content.append(Paragraph("PROFESSIONAL EXPERIENCE", section_style))
            for exp in cv_data.experience:
                exp_content = self.format_experience_entry(exp, body_style, font_size)
                content.extend(exp_content)
            content.append(Spacer(1, 0.15 * inch))
        
        # Education
        if cv_data.education:
            content.append(Paragraph("EDUCATION", section_style))
            for edu in cv_data.education:
                edu_content = self.format_education_entry(edu, body_style, font_size)
                content.extend(edu_content)
            content.append(Spacer(1, 0.15 * inch))
        
        # Skills
        if cv_data.skills:
            content.append(Paragraph("SKILLS", section_style))
            skills_content = self.format_skills_section(cv_data.skills, body_style)
            content.extend(skills_content)
        
        return content
    
    def format_contact_info(self, contact: Dict[str, str]) -> str:
        """Format contact information for PDF"""
        parts = []
        
        if contact.get('name'):
            parts.append(f"<b>{contact['name']}</b>")
        
        if contact.get('title'):
            parts.append(contact['title'])
        
        contact_details = []
        if contact.get('email'):
            contact_details.append(contact['email'])
        if contact.get('phone'):
            contact_details.append(contact['phone'])
        if contact.get('linkedin'):
            contact_details.append(contact['linkedin'])
        if contact.get('github'):
            contact_details.append(contact['github'])
        
        if contact_details:
            parts.append(' | '.join(contact_details))
        
        if contact.get('address'):
            parts.append(contact['address'])
        
        return '<br/>'.join(parts)
    
    def format_experience_entry(self, exp: Dict[str, Any], body_style, font_size: int):
        """Format single experience entry"""
        content = []
        
        # Job title and company
        title_style = ParagraphStyle(
            'JobTitle',
            parent=body_style,
            fontSize=font_size + 1,
            textColor=black,
            spaceBefore=6,
            spaceAfter=2
        )
        
        title_text = f"<b>{exp.get('title', '')}</b>"
        if exp.get('company'):
            title_text += f" at <b>{exp['company']}</b>"
        if exp.get('dates'):
            title_text += f" ({exp['dates']})"
        
        content.append(Paragraph(title_text, title_style))
        
        # Responsibilities
        if exp.get('responsibilities'):
            for resp in exp['responsibilities']:
                content.append(Paragraph(f"• {resp}", body_style))
        
        content.append(Spacer(1, 0.1 * inch))
        
        return content
    
    def format_education_entry(self, edu: Dict[str, Any], body_style, font_size: int):
        """Format single education entry"""
        content = []
        
        # Degree and institution
        degree_style = ParagraphStyle(
            'Degree',
            parent=body_style,
            fontSize=font_size + 1,
            textColor=black,
            spaceBefore=6,
            spaceAfter=2
        )
        
        degree_text = f"<b>{edu.degree if edu.degree else ''}</b>"
        if edu.institution:
            degree_text += f" - {edu.institution}"
        if edu.dates:
            degree_text += f" ({edu.dates})"
        
        content.append(Paragraph(degree_text, degree_style))
        
        # Details
        if edu.details:
            for detail in edu.details:
                content.append(Paragraph(f"• {detail}", body_style))
        
        content.append(Spacer(1, 0.1 * inch))
        
        return content
    
    def format_skills_section(self, skills, body_style):
        """Format skills section"""
        content = []
        
        if skills.technical:
            content.append(Paragraph("<b>Technical Skills:</b> " + ', '.join(skills.technical), body_style))
        
        if skills.soft:
            content.append(Paragraph("<b>Soft Skills:</b> " + ', '.join(skills.soft), body_style))
        
        return content
    
    def hex_to_color(self, hex_color: str):
        """Convert hex color to ReportLab color"""
        hex_color = hex_color.lstrip('#')
        try:
            r = int(hex_color[0:2], 16) / 255.0
            g = int(hex_color[2:4], 16) / 255.0
            b = int(hex_color[4:6], 16) / 255.0
            from reportlab.lib.colors import Color
            return Color(r, g, b)
        except:
            return black
    
    def export_docx(self, cv_data: CVData, file_path: str, template_name: str = "minimal", settings: Dict[str, Any] = None):
        """Export CV to DOCX format"""
        try:
            doc = Document()
            
            # Set document margins
            margin_inches = settings.get('margins', 20) / 72.0  # Convert pt to inches
            sections = doc.sections
            for section in sections:
                section.top_margin = Inches(margin_inches)
                section.bottom_margin = Inches(margin_inches)
                section.left_margin = Inches(margin_inches)
                section.right_margin = Inches(margin_inches)
            
            # Add content
            self.add_docx_content(doc, cv_data, settings)
            
            # Save document
            doc.save(file_path)
            
            logger.info(f"DOCX exported successfully: {file_path}")
            
        except Exception as e:
            logger.error(f"DOCX export failed: {e}")
            raise
    
    def add_docx_content(self, doc: Document, cv_data: CVData, settings: Dict[str, Any]):
        """Add content to DOCX document"""
        font_size = settings.get('font_size', 12)
        accent_color = settings.get('accent_color', '#3498db')
        
        # Contact information
        if cv_data.contact:
            self.add_docx_contact(doc, cv_data.contact, font_size)
        
        # Summary
        if cv_data.summary:
            self.add_docx_section(doc, "PROFESSIONAL SUMMARY", cv_data.summary, font_size, accent_color)
        
        # Experience
        if cv_data.experience:
            self.add_docx_experience_section(doc, cv_data.experience, font_size, accent_color)
        
        # Education
        if cv_data.education:
            self.add_docx_education_section(doc, cv_data.education, font_size, accent_color)
        
        # Skills
        if cv_data.skills:
            self.add_docx_skills_section(doc, cv_data.skills, font_size, accent_color)
    
    def add_docx_contact(self, doc: Document, contact: Dict[str, str], font_size: int):
        """Add contact information to DOCX"""
        # Name
        if contact.get('name'):
            name_p = doc.add_paragraph()
            name_run = name_p.add_run(contact['name'])
            name_run.font.size = Pt(font_size + 4)
            name_run.font.bold = True
            name_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Title
        if contact.get('title'):
            title_p = doc.add_paragraph()
            title_run = title_p.add_run(contact['title'])
            title_run.font.size = Pt(font_size + 1)
            title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Contact details
        contact_details = []
        if contact.get('email'):
            contact_details.append(contact['email'])
        if contact.get('phone'):
            contact_details.append(contact['phone'])
        if contact.get('linkedin'):
            contact_details.append(contact['linkedin'])
        if contact.get('github'):
            contact_details.append(contact['github'])
        
        if contact_details:
            contact_p = doc.add_paragraph()
            contact_run = contact_p.add_run(' | '.join(contact_details))
            contact_run.font.size = Pt(font_size)
            contact_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Address
        if contact.get('address'):
            addr_p = doc.add_paragraph()
            addr_run = addr_p.add_run(contact['address'])
            addr_run.font.size = Pt(font_size)
            addr_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add spacing
        doc.add_paragraph()
    
    def add_docx_section(self, doc: Document, title: str, content: str, font_size: int, accent_color: str):
        """Add a section to DOCX"""
        # Section title
        title_p = doc.add_paragraph()
        title_run = title_p.add_run(title)
        title_run.font.size = Pt(font_size + 2)
        title_run.font.bold = True
        
        # Add underline
        title_p.add_run().add_break()
        
        # Content
        content_p = doc.add_paragraph()
        content_run = content_p.add_run(content)
        content_run.font.size = Pt(font_size)
        
        doc.add_paragraph()
    
    def add_docx_experience_section(self, doc: Document, experiences: list, font_size: int, accent_color: str):
        """Add experience section to DOCX"""
        # Section title
        title_p = doc.add_paragraph()
        title_run = title_p.add_run("PROFESSIONAL EXPERIENCE")
        title_run.font.size = Pt(font_size + 2)
        title_run.font.bold = True
        
        # Experiences
        for exp in experiences:
            # Job title and company
            job_p = doc.add_paragraph()
            title_text = exp.get('title', '')
            if exp.get('company'):
                title_text += f" at {exp['company']}"
            if exp.get('dates'):
                title_text += f" ({exp['dates']})"
            
            job_run = job_p.add_run(title_text)
            job_run.font.size = Pt(font_size + 1)
            job_run.font.bold = True
            
            # Responsibilities
            if exp.get('responsibilities'):
                for resp in exp['responsibilities']:
                    resp_p = doc.add_paragraph()
                    resp_run = resp_p.add_run(f"• {resp}")
                    resp_run.font.size = Pt(font_size)
                    resp_p.paragraph_format.left_indent = Inches(0.25)
        
        doc.add_paragraph()
    
    def add_docx_education_section(self, doc: Document, education: list, font_size: int, accent_color: str):
        """Add education section to DOCX"""
        # Section title
        title_p = doc.add_paragraph()
        title_run = title_p.add_run("EDUCATION")
        title_run.font.size = Pt(font_size + 2)
        title_run.font.bold = True
        
        # Education entries
        for edu in education:
            # Degree and institution
            edu_p = doc.add_paragraph()
            degree_text = edu.degree if edu.degree else ''
            if edu.institution:
                degree_text += f" - {edu.institution}"
            if edu.dates:
                degree_text += f" ({edu.dates})"
            
            edu_run = edu_p.add_run(degree_text)
            edu_run.font.size = Pt(font_size + 1)
            edu_run.font.bold = True
            
            # Details
            if edu.details:
                for detail in edu.details:
                    detail_p = doc.add_paragraph()
                    detail_run = detail_p.add_run(f"• {detail}")
                    detail_run.font.size = Pt(font_size)
                    detail_p.paragraph_format.left_indent = Inches(0.25)
        
        doc.add_paragraph()
    
    def add_docx_skills_section(self, doc: Document, skills, font_size: int, accent_color: str):
        """Add skills section to DOCX"""
        # Section title
        title_p = doc.add_paragraph()
        title_run = title_p.add_run("SKILLS")
        title_run.font.size = Pt(font_size + 2)
        title_run.font.bold = True
        
        # Technical skills
        if skills.technical:
            tech_p = doc.add_paragraph()
            tech_label = tech_p.add_run("Technical Skills: ")
            tech_label.font.bold = True
            tech_label.font.size = Pt(font_size)
            tech_content = tech_p.add_run(', '.join(skills.technical))
            tech_content.font.size = Pt(font_size)
        
        # Soft skills
        if skills.soft:
            soft_p = doc.add_paragraph()
            soft_label = soft_p.add_run("Soft Skills: ")
            soft_label.font.bold = True
            soft_label.font.size = Pt(font_size)
            soft_content = soft_p.add_run(', '.join(skills.soft))
            soft_content.font.size = Pt(font_size)
