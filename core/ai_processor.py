"""
AI Processor
Core AI processing engine for CV text analysis and structuring using spaCy
"""

import logging
import re
from typing import Dict, List, Optional, Tuple
from datetime import datetime

# NLP imports with fallback
try:
    import spacy
    from spacy.matcher import Matcher
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False
    spacy = None
    Matcher = None

from models.cv_data import (
    CVData, ContactInfo, ExperienceEntry, EducationEntry, 
    SkillsData, Skill, ProjectEntry
)
from core.text_parser import TextParser
from utils.validators import EmailValidator, PhoneValidator

logger = logging.getLogger(__name__)

class AIProcessor:
    """AI-powered CV text processing and analysis"""
    
    def __init__(self):
        self.text_parser = TextParser()
        self.email_validator = EmailValidator()
        self.phone_validator = PhoneValidator()
        
        # spaCy models
        self.nlp_en = None
        self.nlp_fr = None
        
        # Matchers for pattern recognition
        self.contact_matcher = None
        self.experience_matcher = None
        self.education_matcher = None
        
        self.initialize_nlp_models()
        self.setup_matchers()
        
    def initialize_nlp_models(self):
        """Initialize spaCy NLP models"""
        if not SPACY_AVAILABLE:
            logger.warning("spaCy not available, using basic text processing")
            return
        
        # Try to load English model
        try:
            self.nlp_en = spacy.load("en_core_web_sm")
            logger.info("Loaded English spaCy model: en_core_web_sm")
        except OSError:
            try:
                self.nlp_en = spacy.load("en_core_web_md")
                logger.info("Loaded English spaCy model: en_core_web_md")
            except OSError:
                logger.warning("English model not found, using basic processing")
        
        # Try to load French model
        try:
            self.nlp_fr = spacy.load("fr_core_news_sm")
            logger.info("Loaded French spaCy model: fr_core_news_sm")
        except OSError:
            logger.warning("French model not found, using basic processing")
    
    def setup_matchers(self):
        """Setup pattern matchers for different CV sections"""
        if not self.nlp_en:
            return
        
        # Contact information matcher
        self.contact_matcher = Matcher(self.nlp_en.vocab)
        
        # Email patterns
        self.contact_matcher.add("EMAIL", [[{"LIKE_EMAIL": True}]])
        
        # Phone patterns
        phone_patterns = [
            [{"TEXT": {"REGEX": r"\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}"}}],
            [{"TEXT": {"REGEX": r"\+?[0-9]{1,4}[-.\s]?[0-9]{1,4}[-.\s]?[0-9]{1,4}[-.\s]?[0-9]{1,4}"}}]
        ]
        for pattern in phone_patterns:
            self.contact_matcher.add("PHONE", [pattern])
        
        # Experience section matcher
        self.experience_matcher = Matcher(self.nlp_en.vocab)
        
        # Job title patterns
        job_patterns = [
            [{"LOWER": {"IN": ["senior", "junior", "lead", "principal", "staff"]}},
             {"POS": "NOUN"}],
            [{"LOWER": {"IN": ["software", "web", "mobile", "frontend", "backend", "full-stack"]}},
             {"LOWER": {"IN": ["engineer", "developer", "architect", "designer"]}}],
            [{"LOWER": "project"}, {"LOWER": "manager"}],
            [{"LOWER": "product"}, {"LOWER": "manager"}],
            [{"LOWER": "data"}, {"LOWER": {"IN": ["scientist", "analyst", "engineer"]}}]
        ]
        for pattern in job_patterns:
            self.experience_matcher.add("JOB_TITLE", [pattern])
        
        # Education matcher
        self.education_matcher = Matcher(self.nlp_en.vocab)
        
        # Degree patterns
        degree_patterns = [
            [{"LOWER": {"IN": ["bachelor", "bachelor's", "bs", "ba", "bsc"]}},
             {"LOWER": "of", "OP": "?"}, 
             {"LOWER": {"IN": ["science", "arts", "engineering"]}}],
            [{"LOWER": {"IN": ["master", "master's", "ms", "ma", "msc"]}},
             {"LOWER": "of", "OP": "?"}, 
             {"LOWER": {"IN": ["science", "arts", "engineering", "business"]}}],
            [{"LOWER": {"IN": ["phd", "doctorate", "doctoral"]}},
             {"LOWER": "in", "OP": "?"}],
            [{"LOWER": {"IN": ["mba", "md", "jd"]}}]
        ]
        for pattern in degree_patterns:
            self.education_matcher.add("DEGREE", [pattern])
    
    def process_text(self, raw_text: str, language: str = "auto") -> CVData:
        """
        Process raw CV text and extract structured information
        
        Args:
            raw_text: Raw CV text input
            language: Language preference ("auto", "en", "fr")
            
        Returns:
            CVData object with extracted information
        """
        logger.info("Starting AI processing of CV text")
        
        if not raw_text or not raw_text.strip():
            raise ValueError("No text provided for processing")
        
        # Clean and normalize text
        cleaned_text = self.text_parser.clean_text(raw_text)
        
        # Detect language if auto
        if language == "auto":
            language = self.detect_language(cleaned_text)
        
        # Parse sections
        sections = self.text_parser.parse_sections(cleaned_text)
        
        # Create CV data object
        cv_data = CVData()
        
        # Extract information from each section
        cv_data.contact_info = self.extract_contact_info(sections, cleaned_text)
        cv_data.professional_summary = self.extract_summary(sections)
        cv_data.experience_entries = self.extract_experience(sections, language)
        cv_data.education_entries = self.extract_education(sections, language)
        cv_data.skills_data = self.extract_skills(sections, language)
        cv_data.project_entries = self.extract_projects(sections, language)
        
        # Set modification time
        cv_data.update_modification_time()
        
        logger.info("AI processing completed successfully")
        return cv_data
    
    def detect_language(self, text: str) -> str:
        """Detect text language"""
        # Simple language detection based on common words
        english_words = ["the", "and", "of", "to", "in", "for", "with", "on", "at", "by"]
        french_words = ["le", "de", "et", "à", "un", "il", "être", "et", "en", "avoir"]
        
        text_lower = text.lower()
        
        en_count = sum(1 for word in english_words if word in text_lower)
        fr_count = sum(1 for word in french_words if word in text_lower)
        
        return "fr" if fr_count > en_count else "en"
    
    def extract_contact_info(self, sections: Dict[str, str], full_text: str) -> ContactInfo:
        """Extract contact information"""
        logger.debug("Extracting contact information")
        
        contact_info = ContactInfo()
        
        # Look for contact info in header or dedicated contact section
        contact_text = ""
        if "contact" in sections:
            contact_text = sections["contact"]
        elif "header" in sections:
            contact_text = sections["header"]
        else:
            # Use first few lines
            lines = full_text.split('\n')[:10]
            contact_text = '\n'.join(lines)
        
        # Extract name (usually first non-empty line or largest text block)
        name = self.extract_name(contact_text, full_text)
        if name:
            contact_info.full_name = name
        
        # Extract professional title
        title = self.extract_professional_title(contact_text, full_text)
        if title:
            contact_info.professional_title = title
        
        # Extract email
        email = self.extract_email(contact_text)
        if email:
            contact_info.email = email
        
        # Extract phone
        phone = self.extract_phone(contact_text)
        if phone:
            contact_info.phone = phone
        
        # Extract address
        address = self.extract_address(contact_text)
        if address:
            contact_info.address = address
        
        # Extract URLs
        urls = self.extract_urls(contact_text + "\n" + full_text)
        for url in urls:
            if "linkedin" in url.lower():
                contact_info.linkedin_url = url
            elif "github" in url.lower():
                contact_info.github_url = url
            else:
                contact_info.website_url = url
        
        return contact_info
    
    def extract_name(self, contact_text: str, full_text: str) -> Optional[str]:
        """Extract person's name"""
        lines = contact_text.split('\n')
        
        # Look for name patterns in first few lines
        for line in lines[:5]:
            line = line.strip()
            if not line:
                continue
                
            # Skip lines that look like job titles or contact info
            if any(keyword in line.lower() for keyword in 
                   ['engineer', 'developer', 'manager', 'director', 'analyst',
                    '@', 'phone', 'email', 'address', 'linkedin', 'github']):
                continue
            
            # Check if line looks like a name (2-4 words, mostly alphabetic)
            words = line.split()
            if 2 <= len(words) <= 4:
                if all(word.replace('-', '').replace("'", '').isalpha() for word in words):
                    if all(word[0].isupper() for word in words):  # Capitalized
                        return line
        
        # If using spaCy, try NER
        if self.nlp_en:
            doc = self.nlp_en(contact_text[:500])  # Limit processing
            for ent in doc.ents:
                if ent.label_ == "PERSON" and len(ent.text.split()) >= 2:
                    return ent.text
        
        return None
    
    def extract_professional_title(self, contact_text: str, full_text: str) -> Optional[str]:
        """Extract professional title/job title"""
        lines = contact_text.split('\n')
        
        # Common job title keywords
        job_keywords = [
            'engineer', 'developer', 'architect', 'manager', 'director',
            'analyst', 'consultant', 'specialist', 'coordinator', 'lead',
            'senior', 'junior', 'principal', 'staff', 'associate',
            'designer', 'scientist', 'researcher', 'administrator'
        ]
        
        for line in lines[:10]:
            line = line.strip()
            if not line or '@' in line or 'phone' in line.lower():
                continue
            
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in job_keywords):
                # Clean up the title
                if len(line.split()) <= 6:  # Reasonable title length
                    return line
        
        return None
    
    def extract_email(self, text: str) -> Optional[str]:
        """Extract email address"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        
        if emails:
            # Validate and return first valid email
            for email in emails:
                if self.email_validator.validate(email):
                    return email
        
        return None
    
    def extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number"""
        # Common phone patterns
        phone_patterns = [
            r'\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}',  # US format
            r'\+?[0-9]{1,4}[-.\s]?[0-9]{1,4}[-.\s]?[0-9]{1,4}[-.\s]?[0-9]{1,4}',  # International
        ]
        
        for pattern in phone_patterns:
            phones = re.findall(pattern, text)
            if phones:
                # Clean up the phone number
                phone = phones[0].strip()
                if self.phone_validator.validate(phone):
                    return phone
        
        return None
    
    def extract_address(self, text: str) -> Optional[str]:
        """Extract address"""
        lines = text.split('\n')
        
        # Look for address-like patterns
        for line in lines:
            line = line.strip()
            if not line or '@' in line or 'phone' in line.lower():
                continue
            
            # Check for address indicators
            address_indicators = [
                r'\d+\s+\w+\s+(street|st|avenue|ave|road|rd|drive|dr|lane|ln)',
                r'\w+,\s*[A-Z]{2}\s*\d{5}',  # City, State ZIP
                r'\w+,\s*\w+\s*\w*\s*[A-Z]{2,3}\s*\w*',  # City, State/Country
            ]
            
            for pattern in address_indicators:
                if re.search(pattern, line, re.IGNORECASE):
                    return line
        
        return None
    
    def extract_urls(self, text: str) -> List[str]:
        """Extract URLs"""
        url_pattern = r'https?://[^\s]+|www\.[^\s]+|[a-zA-Z0-9.-]+\.(com|org|net|edu|gov|io|co)[^\s]*'
        urls = re.findall(url_pattern, text, re.IGNORECASE)
        
        # Clean and validate URLs
        clean_urls = []
        for url in urls:
            url = url.strip('.,;!?')
            if url and len(url) > 5:
                if not url.startswith(('http://', 'https://')):
                    url = 'https://' + url
                clean_urls.append(url)
        
        return clean_urls
    
    def extract_summary(self, sections: Dict[str, str]) -> str:
        """Extract professional summary"""
        summary_keywords = ["summary", "profile", "objective", "about", "overview"]
        
        for keyword in summary_keywords:
            if keyword in sections:
                content = sections[keyword].strip()
                if content:
                    return content
        
        return ""
    
    def extract_experience(self, sections: Dict[str, str], language: str) -> List[ExperienceEntry]:
        """Extract work experience entries"""
        logger.debug("Extracting work experience")
        
        experience_entries = []
        
        # Look for experience section
        exp_text = ""
        exp_keywords = ["experience", "work", "employment", "career", "professional"]
        
        for keyword in exp_keywords:
            if keyword in sections:
                exp_text = sections[keyword]
                break
        
        if not exp_text:
            return experience_entries
        
        # Parse experience entries
        entries = self.parse_experience_entries(exp_text, language)
        
        return entries
    
    def parse_experience_entries(self, text: str, language: str) -> List[ExperienceEntry]:
        """Parse individual experience entries from text"""
        entries = []
        
        # Split by common delimiters
        sections = re.split(r'\n\n+|\n(?=[A-Z][^a-z]*[A-Z])', text)
        
        for section in sections:
            section = section.strip()
            if len(section) < 20:  # Too short to be meaningful
                continue
            
            entry = self.parse_single_experience(section, language)
            if entry and entry.has_content():
                entries.append(entry)
        
        return entries
    
    def parse_single_experience(self, text: str, language: str) -> Optional[ExperienceEntry]:
        """Parse single experience entry"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if len(lines) < 2:
            return None
        
        entry = ExperienceEntry()
        
        # First line usually contains job title and/or company
        first_line = lines[0]
        
        # Try to extract job title and company
        if ' at ' in first_line:
            parts = first_line.split(' at ', 1)
            entry.job_title = parts[0].strip()
            entry.company_name = parts[1].strip()
        elif ' - ' in first_line:
            parts = first_line.split(' - ', 1)
            entry.job_title = parts[0].strip()
            entry.company_name = parts[1].strip()
        else:
            # Assume first line is job title, second line is company
            entry.job_title = first_line
            if len(lines) > 1:
                second_line = lines[1]
                # Check if second line looks like a company
                if not any(char in second_line for char in ['•', '◦', '-', '*']):
                    entry.company_name = second_line
        
        # Look for dates
        date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}|\d{4})'
        
        for line in lines[:3]:  # Check first few lines for dates
            dates = re.findall(date_pattern, line, re.IGNORECASE)
            if len(dates) >= 1:
                if len(dates) == 1:
                    if 'present' in line.lower() or 'current' in line.lower():
                        entry.start_date = dates[0]
                        entry.is_current = True
                    else:
                        entry.start_date = dates[0]
                elif len(dates) == 2:
                    entry.start_date = dates[0]
                    entry.end_date = dates[1]
                break
        
        # Extract responsibilities/achievements (bullet points)
        responsibilities = []
        achievements = []
        
        for line in lines:
            if any(line.startswith(prefix) for prefix in ['•', '◦', '-', '*', '○']):
                # Clean bullet point
                clean_line = re.sub(r'^[•◦\-*○]\s*', '', line).strip()
                if clean_line:
                    if any(keyword in clean_line.lower() for keyword in 
                           ['achieved', 'improved', 'increased', 'decreased', 'led', 'managed']):
                        achievements.append(clean_line)
                    else:
                        responsibilities.append(clean_line)
        
        if responsibilities:
            entry.responsibilities = responsibilities
        if achievements:
            entry.achievements = achievements
        
        return entry
    
    def extract_education(self, sections: Dict[str, str], language: str) -> List[EducationEntry]:
        """Extract education entries"""
        logger.debug("Extracting education")
        
        education_entries = []
        
        # Look for education section
        edu_text = ""
        edu_keywords = ["education", "academic", "qualification", "degree"]
        
        for keyword in edu_keywords:
            if keyword in sections:
                edu_text = sections[keyword]
                break
        
        if not edu_text:
            return education_entries
        
        # Parse education entries
        entries = self.parse_education_entries(edu_text, language)
        
        return entries
    
    def parse_education_entries(self, text: str, language: str) -> List[EducationEntry]:
        """Parse individual education entries from text"""
        entries = []
        
        # Split by common delimiters
        sections = re.split(r'\n\n+|\n(?=[A-Z][^a-z]*)', text)
        
        for section in sections:
            section = section.strip()
            if len(section) < 15:  # Too short
                continue
            
            entry = self.parse_single_education(section, language)
            if entry and entry.has_content():
                entries.append(entry)
        
        return entries
    
    def parse_single_education(self, text: str, language: str) -> Optional[EducationEntry]:
        """Parse single education entry"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if not lines:
            return None
        
        entry = EducationEntry()
        
        # Look for degree patterns
        degree_patterns = [
            r'(bachelor|master|phd|doctorate|mba|md|jd|bs|ba|ms|ma|bsc|msc).*?(of|in|degree)',
            r'(bachelor\'?s?|master\'?s?|doctorate|doctoral).*?(degree|of|in)',
        ]
        
        degree_found = False
        for line in lines:
            for pattern in degree_patterns:
                match = re.search(pattern, line, re.IGNORECASE)
                if match:
                    entry.degree = line.strip()
                    degree_found = True
                    break
            if degree_found:
                break
        
        # If no degree pattern found, assume first line is degree
        if not degree_found and lines:
            entry.degree = lines[0]
        
        # Look for institution
        for line in lines:
            # Skip lines that look like degrees or dates
            if entry.degree and line == entry.degree:
                continue
            
            # Check if line looks like an institution
            if any(word in line.lower() for word in ['university', 'college', 'institute', 'school']):
                entry.institution = line.strip()
                break
        
        # Look for dates
        date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}|\d{4})'
        
        for line in lines:
            dates = re.findall(date_pattern, line, re.IGNORECASE)
            if len(dates) >= 1:
                if len(dates) == 1:
                    entry.start_date = dates[0]
                elif len(dates) == 2:
                    entry.start_date = dates[0]
                    entry.end_date = dates[1]
                break
        
        return entry
    
    def extract_skills(self, sections: Dict[str, str], language: str) -> SkillsData:
        """Extract skills information"""
        logger.debug("Extracting skills")
        
        skills_data = SkillsData()
        
        # Look for skills section
        skills_text = ""
        skills_keywords = ["skills", "competencies", "expertise", "technologies", "tools"]
        
        for keyword in skills_keywords:
            if keyword in sections:
                skills_text = sections[keyword]
                break
        
        if not skills_text:
            return skills_data
        
        # Parse skills
        technical_skills, soft_skills, languages = self.parse_skills(skills_text, language)
        
        skills_data.technical_skills = technical_skills
        skills_data.soft_skills = soft_skills
        skills_data.languages = languages
        
        return skills_data
    
    def parse_skills(self, text: str, language: str) -> Tuple[List[Skill], List[Skill], List[Skill]]:
        """Parse skills from text"""
        technical_skills = []
        soft_skills = []
        languages = []
        
        # Common technical skill keywords
        tech_keywords = [
            'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust',
            'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'spring',
            'html', 'css', 'sql', 'mongodb', 'postgresql', 'mysql',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins',
            'git', 'linux', 'windows', 'macos', 'android', 'ios'
        ]
        
        # Common soft skill keywords
        soft_keywords = [
            'leadership', 'communication', 'teamwork', 'problem solving',
            'critical thinking', 'time management', 'project management',
            'adaptability', 'creativity', 'attention to detail'
        ]
        
        # Common language names
        language_keywords = [
            'english', 'spanish', 'french', 'german', 'italian', 'portuguese',
            'chinese', 'japanese', 'korean', 'arabic', 'russian', 'hindi'
        ]
        
        # Split text into potential skills
        # Handle both comma-separated and bullet point lists
        skills_text = re.sub(r'[•◦\-*○]\s*', '', text)  # Remove bullet points
        skill_items = re.split(r'[,\n]+', skills_text)
        
        for item in skill_items:
            item = item.strip()
            if not item or len(item) < 2:
                continue
            
            item_lower = item.lower()
            
            # Categorize skill
            skill = Skill(name=item)
            
            if any(keyword in item_lower for keyword in tech_keywords):
                skill.category = "technical"
                technical_skills.append(skill)
            elif any(keyword in item_lower for keyword in soft_keywords):
                skill.category = "soft"
                soft_skills.append(skill)
            elif any(keyword in item_lower for keyword in language_keywords):
                skill.category = "language"
                languages.append(skill)
            else:
                # Default to technical if contains programming-related terms
                if any(term in item_lower for term in ['.js', '.py', 'framework', 'library', 'api']):
                    skill.category = "technical"
                    technical_skills.append(skill)
                else:
                    skill.category = "technical"  # Default category
                    technical_skills.append(skill)
        
        return technical_skills, soft_skills, languages
    
    def extract_projects(self, sections: Dict[str, str], language: str) -> List[ProjectEntry]:
        """Extract project entries"""
        logger.debug("Extracting projects")
        
        project_entries = []
        
        # Look for projects section
        projects_text = ""
        project_keywords = ["projects", "portfolio", "work samples", "personal projects"]
        
        for keyword in project_keywords:
            if keyword in sections:
                projects_text = sections[keyword]
                break
        
        if not projects_text:
            return project_entries
        
        # Parse project entries
        entries = self.parse_project_entries(projects_text, language)
        
        return entries
    
    def parse_project_entries(self, text: str, language: str) -> List[ProjectEntry]:
        """Parse individual project entries from text"""
        entries = []
        
        # Split by common delimiters
        sections = re.split(r'\n\n+|\n(?=[A-Z][^a-z]*)', text)
        
        for section in sections:
            section = section.strip()
            if len(section) < 20:  # Too short
                continue
            
            entry = self.parse_single_project(section, language)
            if entry and entry.has_content():
                entries.append(entry)
        
        return entries
    
    def parse_single_project(self, text: str, language: str) -> Optional[ProjectEntry]:
        """Parse single project entry"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if not lines:
            return None
        
        entry = ProjectEntry()
        
        # First line is usually the project name
        entry.name = lines[0]
        
        # Look for URLs
        url_pattern = r'https?://[^\s]+'
        for line in lines:
            urls = re.findall(url_pattern, line)
            for url in urls:
                if 'github' in url.lower():
                    entry.github_url = url
                else:
                    entry.url = url
        
        # Extract description (non-URL lines)
        description_lines = []
        for line in lines[1:]:  # Skip first line (name)
            if not re.search(url_pattern, line):
                # Clean bullet points
                clean_line = re.sub(r'^[•◦\-*○]\s*', '', line).strip()
                if clean_line:
                    description_lines.append(clean_line)
        
        if description_lines:
            entry.description = ' '.join(description_lines)
        
        return entry
    
    def enhance_cv_data(self, cv_data: CVData) -> CVData:
        """Enhance CV data with AI suggestions and improvements"""
        logger.debug("Enhancing CV data with AI suggestions")
        
        # This could include:
        # - Grammar checking and correction
        # - Skill suggestions based on experience
        # - Professional summary enhancement
        # - Achievement quantification suggestions
        
        # For now, just return the original data
        # Future enhancements could use more advanced NLP models
        
        return cv_data
    
    def validate_extracted_data(self, cv_data: CVData) -> List[str]:
        """Validate extracted CV data and return issues"""
        issues = []
        
        # Validate contact information
        if not cv_data.contact_info.full_name:
            issues.append("Name not found in the text")
        
        if not cv_data.contact_info.email:
            issues.append("Email address not found")
        elif not self.email_validator.validate(cv_data.contact_info.email):
            issues.append("Email address appears invalid")
        
        if cv_data.contact_info.phone and not self.phone_validator.validate(cv_data.contact_info.phone):
            issues.append("Phone number appears invalid")
        
        # Validate experience entries
        if not cv_data.experience_entries:
            issues.append("No work experience found")
        else:
            for i, exp in enumerate(cv_data.experience_entries):
                if not exp.job_title and not exp.company_name:
                    issues.append(f"Experience entry {i+1} is missing job title and company")
        
        # Validate skills
        total_skills = (len(cv_data.skills_data.technical_skills) + 
                       len(cv_data.skills_data.soft_skills) + 
                       len(cv_data.skills_data.languages))
        if total_skills == 0:
            issues.append("No skills found in the text")
        
        return issues
