"""
Text Parser
Utility for cleaning, normalizing, and parsing CV text into sections
"""

import logging
import re
from typing import Dict, List, Optional, Tuple
from collections import defaultdict

logger = logging.getLogger(__name__)

class TextParser:
    """Text parsing utilities for CV processing"""
    
    def __init__(self):
        # Common section headers and their variations
        self.section_headers = {
            'contact': [
                'contact', 'contact information', 'personal details', 
                'contact details', 'personal information'
            ],
            'summary': [
                'summary', 'profile', 'professional summary', 'career summary',
                'professional profile', 'executive summary', 'about', 'overview',
                'career overview', 'professional overview', 'objective',
                'career objective', 'professional objective'
            ],
            'experience': [
                'experience', 'work experience', 'professional experience',
                'employment', 'employment history', 'career history',
                'work history', 'professional background', 'career'
            ],
            'education': [
                'education', 'educational background', 'academic background',
                'qualifications', 'academic qualifications', 'academic history',
                'degrees', 'certifications'
            ],
            'skills': [
                'skills', 'technical skills', 'core competencies', 
                'competencies', 'expertise', 'technologies', 'tools',
                'programming languages', 'software', 'platforms'
            ],
            'projects': [
                'projects', 'personal projects', 'key projects',
                'notable projects', 'portfolio', 'work samples'
            ],
            'achievements': [
                'achievements', 'accomplishments', 'awards', 'honors',
                'recognition', 'notable achievements'
            ],
            'languages': [
                'languages', 'language skills', 'spoken languages',
                'foreign languages'
            ],
            'interests': [
                'interests', 'hobbies', 'personal interests',
                'activities', 'extracurricular'
            ]
        }
        
        # Patterns for detecting section boundaries
        self.section_patterns = [
            r'^([A-Z\s]{2,}):?\s*$',  # ALL CAPS headers
            r'^([A-Z][a-z\s]{2,}):?\s*$',  # Title Case headers
            r'^([A-Z][A-Z\s]+)$',  # Mixed caps
            r'^\*+\s*([A-Za-z\s]+)\s*\*+$',  # Surrounded by asterisks
            r'^-+\s*([A-Za-z\s]+)\s*-+$',  # Surrounded by dashes
            r'^=+\s*([A-Za-z\s]+)\s*=+$',  # Surrounded by equals
        ]
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize input text
        
        Args:
            text: Raw input text
            
        Returns:
            Cleaned and normalized text
        """
        logger.debug("Cleaning input text")
        
        if not text:
            return ""
        
        # Normalize line endings
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        
        # Remove excessive whitespace but preserve line structure
        lines = []
        for line in text.split('\n'):
            # Remove trailing/leading whitespace
            line = line.strip()
            
            # Replace multiple spaces with single space
            line = re.sub(r'\s+', ' ', line)
            
            lines.append(line)
        
        # Remove excessive empty lines (more than 2 consecutive)
        cleaned_lines = []
        empty_count = 0
        
        for line in lines:
            if not line:
                empty_count += 1
                if empty_count <= 2:
                    cleaned_lines.append(line)
            else:
                empty_count = 0
                cleaned_lines.append(line)
        
        # Join lines back
        text = '\n'.join(cleaned_lines)
        
        # Remove common formatting artifacts
        text = self.remove_formatting_artifacts(text)
        
        # Normalize common characters
        text = self.normalize_characters(text)
        
        logger.debug(f"Text cleaned: {len(text)} characters")
        return text
    
    def remove_formatting_artifacts(self, text: str) -> str:
        """Remove common formatting artifacts from text"""
        
        # Remove page numbers
        text = re.sub(r'^\s*Page\s+\d+\s*$', '', text, flags=re.MULTILINE | re.IGNORECASE)
        text = re.sub(r'^\s*\d+\s*/\s*\d+\s*$', '', text, flags=re.MULTILINE)
        
        # Remove common headers/footers
        text = re.sub(r'^\s*Curriculum\s+Vitae\s*$', '', text, flags=re.MULTILINE | re.IGNORECASE)
        text = re.sub(r'^\s*Resume\s*$', '', text, flags=re.MULTILINE | re.IGNORECASE)
        
        # Remove repeated decorative characters
        text = re.sub(r'^[=\-_*]{3,}$', '', text, flags=re.MULTILINE)
        
        # Remove common document metadata
        text = re.sub(r'Created\s+by:.*$', '', text, flags=re.MULTILINE | re.IGNORECASE)
        text = re.sub(r'Last\s+updated:.*$', '', text, flags=re.MULTILINE | re.IGNORECASE)
        
        return text
    
    def normalize_characters(self, text: str) -> str:
        """Normalize special characters"""
        
        # Replace various bullet points with standard ones
        bullet_chars = ['•', '◦', '▪', '▫', '‣', '⁃', '∙']
        for char in bullet_chars:
            text = text.replace(char, '•')
        
        # Normalize quotes
        text = re.sub(r'[""„"]', '"', text)
        text = re.sub(r'[''`]', "'", text)
        
        # Normalize dashes
        text = re.sub(r'[–—]', '-', text)
        
        # Normalize ellipsis
        text = re.sub(r'…', '...', text)
        
        return text
    
    def parse_sections(self, text: str) -> Dict[str, str]:
        """
        Parse text into logical sections
        
        Args:
            text: Cleaned input text
            
        Returns:
            Dictionary mapping section names to content
        """
        logger.debug("Parsing text into sections")
        
        if not text.strip():
            return {}
        
        lines = text.split('\n')
        sections = {}
        current_section = 'header'  # Default section for content before first header
        current_content = []
        
        for i, line in enumerate(lines):
            # Check if this line is a section header
            section_name = self.identify_section_header(line)
            
            if section_name:
                # Save previous section if it has content
                if current_content:
                    content = '\n'.join(current_content).strip()
                    if content:
                        sections[current_section] = content
                
                # Start new section
                current_section = section_name
                current_content = []
            else:
                # Add line to current section
                current_content.append(line)
        
        # Don't forget the last section
        if current_content:
            content = '\n'.join(current_content).strip()
            if content:
                sections[current_section] = content
        
        # Post-process sections
        sections = self.post_process_sections(sections)
        
        logger.debug(f"Found {len(sections)} sections: {list(sections.keys())}")
        return sections
    
    def identify_section_header(self, line: str) -> Optional[str]:
        """
        Identify if a line is a section header and return the section type
        
        Args:
            line: Line of text to check
            
        Returns:
            Section name if identified, None otherwise
        """
        if not line.strip():
            return None
        
        line_clean = line.strip()
        
        # Skip lines that are too long to be headers
        if len(line_clean) > 50:
            return None
        
        # Skip lines with common non-header patterns
        if any(pattern in line_clean.lower() for pattern in 
               ['@', 'http', 'www', 'phone:', 'email:', '+1', '(', ')']):
            return None
        
        # Extract potential header text using patterns
        header_text = None
        
        for pattern in self.section_patterns:
            match = re.match(pattern, line_clean)
            if match:
                header_text = match.group(1).strip().lower()
                break
        
        # If no pattern matched, check if line could be a simple header
        if not header_text:
            # Check if line is all caps or title case and short enough
            words = line_clean.split()
            if len(words) <= 4:
                if (line_clean.isupper() or 
                    line_clean.istitle() or 
                    (len(words) <= 2 and all(word[0].isupper() for word in words))):
                    header_text = line_clean.lower()
        
        if not header_text:
            return None
        
        # Map header text to standard section names
        return self.map_header_to_section(header_text)
    
    def map_header_to_section(self, header_text: str) -> Optional[str]:
        """
        Map header text to standard section name
        
        Args:
            header_text: Normalized header text
            
        Returns:
            Standard section name or None
        """
        header_clean = header_text.lower().strip(':').strip()
        
        # Direct mapping first
        for section, variations in self.section_headers.items():
            if header_clean in [v.lower() for v in variations]:
                return section
        
        # Fuzzy matching for common variations
        for section, variations in self.section_headers.items():
            for variation in variations:
                # Check for partial matches
                if variation.lower() in header_clean or header_clean in variation.lower():
                    # Additional validation to avoid false positives
                    if len(header_clean) >= 3 and len(variation) >= 3:
                        return section
        
        # Special handling for common patterns
        if any(word in header_clean for word in ['work', 'job', 'career', 'employ']):
            return 'experience'
        
        if any(word in header_clean for word in ['school', 'college', 'university', 'degree']):
            return 'education'
        
        if any(word in header_clean for word in ['technical', 'programming', 'software']):
            return 'skills'
        
        return None
    
    def post_process_sections(self, sections: Dict[str, str]) -> Dict[str, str]:
        """
        Post-process parsed sections for better organization
        
        Args:
            sections: Raw parsed sections
            
        Returns:
            Cleaned and organized sections
        """
        processed = {}
        
        for section_name, content in sections.items():
            if not content.strip():
                continue
            
            # Clean section content
            content = self.clean_section_content(content)
            
            if content:
                processed[section_name] = content
        
        # Merge related sections
        processed = self.merge_related_sections(processed)
        
        # Extract contact info from header if no dedicated contact section
        if 'contact' not in processed and 'header' in processed:
            contact_info = self.extract_contact_from_header(processed['header'])
            if contact_info:
                processed['contact'] = contact_info
        
        return processed
    
    def clean_section_content(self, content: str) -> str:
        """Clean individual section content"""
        
        # Remove empty lines at start and end
        content = content.strip()
        
        # Remove section header repetition (sometimes headers get included)
        lines = content.split('\n')
        if lines:
            first_line = lines[0].strip()
            # If first line looks like a header, remove it
            if (len(first_line.split()) <= 4 and 
                (first_line.isupper() or first_line.istitle())):
                content = '\n'.join(lines[1:]).strip()
        
        return content
    
    def merge_related_sections(self, sections: Dict[str, str]) -> Dict[str, str]:
        """Merge sections that should be combined"""
        
        # Sections that can be merged
        merge_map = {
            'skills': ['technical_skills', 'competencies', 'technologies', 'tools'],
            'experience': ['work_history', 'career_history', 'employment'],
            'education': ['academic_background', 'qualifications'],
            'achievements': ['accomplishments', 'awards', 'honors']
        }
        
        merged = sections.copy()
        
        for main_section, aliases in merge_map.items():
            content_parts = []
            
            # Collect content from main section
            if main_section in merged:
                content_parts.append(merged[main_section])
            
            # Collect content from aliases
            for alias in aliases:
                if alias in merged:
                    content_parts.append(merged[alias])
                    del merged[alias]  # Remove alias section
            
            # Merge content if we have multiple parts
            if len(content_parts) > 1:
                merged[main_section] = '\n\n'.join(content_parts)
            elif content_parts and main_section not in merged:
                merged[main_section] = content_parts[0]
        
        return merged
    
    def extract_contact_from_header(self, header_content: str) -> str:
        """Extract contact information from header section"""
        
        contact_lines = []
        
        for line in header_content.split('\n'):
            line = line.strip()
            if not line:
                continue
            
            # Check if line contains contact information
            if any(indicator in line.lower() for indicator in 
                   ['@', 'email', 'phone', 'tel:', 'mobile', 'linkedin', 
                    'github', 'www', 'http', '.com', '.org']):
                contact_lines.append(line)
            
            # Check for phone number patterns
            elif re.search(r'[+]?[\d\s\-\(\)]{10,}', line):
                contact_lines.append(line)
            
            # Check for address-like patterns
            elif re.search(r'\d+\s+\w+.*\w+', line) and len(line.split()) >= 3:
                contact_lines.append(line)
        
        return '\n'.join(contact_lines) if contact_lines else ""
    
    def detect_text_structure(self, text: str) -> Dict[str, any]:
        """
        Analyze text structure and provide metadata
        
        Returns:
            Dictionary with structure information
        """
        lines = text.split('\n')
        
        structure = {
            'total_lines': len(lines),
            'non_empty_lines': len([l for l in lines if l.strip()]),
            'has_bullets': bool(re.search(r'[•◦▪▫‣⁃∙-]\s', text)),
            'has_sections': False,
            'potential_headers': [],
            'word_count': len(text.split()),
            'char_count': len(text)
        }
        
        # Detect potential headers
        for line in lines:
            line = line.strip()
            if self.identify_section_header(line):
                structure['potential_headers'].append(line)
        
        structure['has_sections'] = len(structure['potential_headers']) > 0
        
        return structure
    
    def split_into_entries(self, text: str, entry_type: str = 'experience') -> List[str]:
        """
        Split section text into individual entries
        
        Args:
            text: Section text to split
            entry_type: Type of entries (experience, education, projects)
            
        Returns:
            List of individual entry texts
        """
        if not text.strip():
            return []
        
        # Common splitting patterns
        patterns = [
            r'\n\n+',  # Double line breaks
            r'\n(?=[A-Z][^a-z]*[A-Z])',  # Line starting with caps
            r'\n(?=\d{4})',  # Line starting with year
            r'\n(?=[A-Z][a-z]+\s[A-Z])',  # Title case patterns
        ]
        
        # Try different splitting approaches
        entries = [text]  # Start with whole text
        
        for pattern in patterns:
            new_entries = []
            for entry in entries:
                parts = re.split(pattern, entry)
                new_entries.extend([part.strip() for part in parts if part.strip()])
            
            # Only use this split if it produces reasonable entries
            if all(len(entry.split()) >= 5 for entry in new_entries):
                entries = new_entries
                break
        
        # Filter out entries that are too short
        entries = [entry for entry in entries if len(entry.split()) >= 5]
        
        return entries
