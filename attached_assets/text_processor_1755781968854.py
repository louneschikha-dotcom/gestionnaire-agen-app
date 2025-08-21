"""
Text processing utilities for CV content
"""

import re
import logging
from typing import List, Dict, Tuple

logger = logging.getLogger(__name__)

class TextProcessor:
    """Text processing and cleaning utilities"""
    
    def __init__(self):
        # Common CV section headers in multiple languages
        self.section_patterns = {
            'contact': [
                r'\b(contact|coordonnées|personal\s+(?:info|details)|contact\s+(?:info|details))\b',
                r'\b(phone|email|address|linkedin|github)\b'
            ],
            'summary': [
                r'\b(summary|résumé|objective|profil|about\s+me|personal\s+statement)\b',
                r'\b(overview|introduction|career\s+summary)\b'
            ],
            'experience': [
                r'\b(experience|expérience|work\s+experience|employment|career|professional\s+experience)\b',
                r'\b(work\s+history|job\s+history|employment\s+history)\b'
            ],
            'education': [
                r'\b(education|éducation|formation|academic\s+background|qualifications)\b',
                r'\b(studies|diplomas|degrees|certifications)\b'
            ],
            'skills': [
                r'\b(skills|compétences|technical\s+skills|expertise|abilities)\b',
                r'\b(technologies|tools|programming|software)\b'
            ]
        }
        
        # Date patterns
        self.date_patterns = [
            r'\b(\d{4})\s*[-–—]\s*(\d{4})\b',  # 2020-2023
            r'\b(\d{4})\s*[-–—]\s*present\b',  # 2020-present
            r'\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+(\d{4})\s*[-–—]\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+(\d{4})\b',  # Jan 2020 - Dec 2023
            r'\b(\d{1,2})/(\d{4})\s*[-–—]\s*(\d{1,2})/(\d{4})\b',  # 01/2020 - 12/2023
        ]
        
        # Email pattern
        self.email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        
        # Phone pattern
        self.phone_pattern = r'(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})(?:\s?(?:ext|x|extension)\.?\s?(\d+))?'
        
        # LinkedIn pattern
        self.linkedin_pattern = r'(?:https?://)?(?:www\.)?linkedin\.com/in/[\w-]+'
        
        # GitHub pattern
        self.github_pattern = r'(?:https?://)?(?:www\.)?github\.com/[\w-]+'
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize input text"""
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\n{3,}', '\n\n', text)  # Max 2 consecutive newlines
        text = re.sub(r'[ \t]{2,}', ' ', text)  # Remove multiple spaces/tabs
        
        # Normalize unicode characters
        text = self.normalize_unicode(text)
        
        # Remove empty lines
        lines = [line.strip() for line in text.split('\n')]
        lines = [line for line in lines if line]
        
        # Remove duplicate consecutive lines
        cleaned_lines = []
        prev_line = ""
        for line in lines:
            if line.lower() != prev_line.lower():
                cleaned_lines.append(line)
                prev_line = line
        
        return '\n'.join(cleaned_lines)
    
    def normalize_unicode(self, text: str) -> str:
        """Normalize unicode characters"""
        # Replace smart quotes and dashes
        replacements = {
            '"': '"', '"': '"', ''': "'", ''': "'",
            '–': '-', '—': '-', '…': '...'
        }
        
        for old, new in replacements.items():
            text = text.replace(old, new)
        
        return text
    
    def extract_contact_info(self, text: str) -> Dict[str, str]:
        """Extract contact information from text"""
        contact_info = {}
        
        # Extract email
        email_match = re.search(self.email_pattern, text, re.IGNORECASE)
        if email_match:
            contact_info['email'] = email_match.group()
        
        # Extract phone
        phone_match = re.search(self.phone_pattern, text)
        if phone_match:
            contact_info['phone'] = phone_match.group()
        
        # Extract LinkedIn
        linkedin_match = re.search(self.linkedin_pattern, text, re.IGNORECASE)
        if linkedin_match:
            contact_info['linkedin'] = linkedin_match.group()
        
        # Extract GitHub
        github_match = re.search(self.github_pattern, text, re.IGNORECASE)
        if github_match:
            contact_info['github'] = github_match.group()
        
        # Extract name (assume first line or lines without email/phone)
        lines = text.split('\n')
        potential_names = []
        
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if (len(line.split()) >= 2 and len(line) < 50 and 
                not re.search(self.email_pattern, line) and 
                not re.search(self.phone_pattern, line) and
                not any(keyword in line.lower() for keyword in ['experience', 'education', 'skills', 'summary'])):
                potential_names.append(line)
        
        if potential_names:
            contact_info['name'] = potential_names[0]
        
        return contact_info
    
    def extract_dates(self, text: str) -> List[Tuple[str, str]]:
        """Extract date ranges from text"""
        dates = []
        
        for pattern in self.date_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                dates.append((match.group(), match.span()))
        
        return dates
    
    def identify_sections(self, text: str) -> Dict[str, List[str]]:
        """Identify CV sections in text"""
        lines = text.split('\n')
        sections = {
            'contact': [],
            'summary': [],
            'experience': [],
            'education': [],
            'skills': [],
            'other': []
        }
        
        current_section = 'other'
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Check if line is a section header
            section_found = False
            for section_name, patterns in self.section_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, line, re.IGNORECASE):
                        current_section = section_name
                        section_found = True
                        break
                if section_found:
                    break
            
            # Add line to current section if it's not a header
            if not section_found:
                sections[current_section].append(line)
        
        return sections
    
    def extract_skills(self, text: str) -> Dict[str, List[str]]:
        """Extract and categorize skills"""
        # Common technical skills
        technical_keywords = [
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust', 'swift',
            'react', 'angular', 'vue', 'node', 'django', 'flask', 'spring', 'laravel',
            'html', 'css', 'sql', 'mongodb', 'postgresql', 'mysql', 'oracle',
            'aws', 'azure', 'docker', 'kubernetes', 'git', 'jenkins', 'terraform',
            'machine learning', 'ai', 'data science', 'tensorflow', 'pytorch',
            'linux', 'windows', 'macos', 'unix', 'bash', 'powershell'
        ]
        
        # Common soft skills
        soft_keywords = [
            'leadership', 'communication', 'teamwork', 'problem solving', 'analytical',
            'creative', 'organized', 'detail oriented', 'time management', 'adaptable',
            'collaborative', 'innovative', 'strategic thinking', 'project management',
            'mentoring', 'training', 'presentation', 'negotiation', 'customer service'
        ]
        
        technical_skills = []
        soft_skills = []
        
        text_lower = text.lower()
        
        # Find technical skills
        for skill in technical_keywords:
            if skill.lower() in text_lower:
                technical_skills.append(skill.title())
        
        # Find soft skills
        for skill in soft_keywords:
            if skill.lower() in text_lower:
                soft_skills.append(skill.title())
        
        return {
            'technical': list(set(technical_skills)),
            'soft': list(set(soft_skills))
        }
    
    def extract_experience_entries(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience entries"""
        entries = []
        lines = text.split('\n')
        
        current_entry = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_entry:
                    entries.append(current_entry)
                    current_entry = {}
                continue
            
            # Check if line contains dates (likely a job title/company line)
            dates = self.extract_dates(line)
            if dates:
                if current_entry:
                    entries.append(current_entry)
                
                current_entry = {
                    'title_company': line,
                    'dates': dates[0][0],
                    'responsibilities': []
                }
            elif line.startswith(('•', '-', '*')) or line.startswith(tuple('0123456789')):
                # This is a responsibility/achievement
                if current_entry:
                    responsibility = line.lstrip('•-* 0123456789.')
                    current_entry['responsibilities'].append(responsibility)
            elif current_entry and len(line.split()) > 3:
                # This might be a responsibility without bullet
                current_entry['responsibilities'].append(line)
        
        # Add last entry
        if current_entry:
            entries.append(current_entry)
        
        return entries
    
    def extract_education_entries(self, text: str) -> List[Dict[str, str]]:
        """Extract education entries"""
        entries = []
        lines = text.split('\n')
        
        current_entry = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                if current_entry:
                    entries.append(current_entry)
                    current_entry = {}
                continue
            
            # Check if line contains dates
            dates = self.extract_dates(line)
            if dates:
                if current_entry:
                    entries.append(current_entry)
                
                current_entry = {
                    'degree_institution': line,
                    'dates': dates[0][0],
                    'details': []
                }
            elif current_entry:
                current_entry['details'].append(line)
        
        # Add last entry
        if current_entry:
            entries.append(current_entry)
        
        return entries
