"""
CV data model for storing and managing CV information
"""

import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field, asdict
import json
import os

logger = logging.getLogger(__name__)

@dataclass
class ContactInfo:
    """Contact information data class"""
    name: str = ""
    title: str = ""
    email: str = ""
    phone: str = ""
    address: str = ""
    linkedin: str = ""
    github: str = ""
    website: str = ""

@dataclass
class ExperienceEntry:
    """Work experience entry data class"""
    title: str = ""
    company: str = ""
    location: str = ""
    dates: str = ""
    responsibilities: List[str] = field(default_factory=list)
    achievements: List[str] = field(default_factory=list)

@dataclass
class EducationEntry:
    """Education entry data class"""
    degree: str = ""
    institution: str = ""
    location: str = ""
    dates: str = ""
    details: List[str] = field(default_factory=list)
    gpa: str = ""
    honors: List[str] = field(default_factory=list)

@dataclass
class SkillsData:
    """Skills data class"""
    technical: List[str] = field(default_factory=list)
    soft: List[str] = field(default_factory=list)
    languages: List[str] = field(default_factory=list)
    certifications: List[str] = field(default_factory=list)

class CVData:
    """Main CV data model for storing all CV information"""
    
    def __init__(self):
        self.contact = ContactInfo()
        self.summary = ""
        self.experience: List[ExperienceEntry] = []
        self.education: List[EducationEntry] = []
        self.skills = SkillsData()
        self.photo_path = ""
        self.metadata = {
            'created_at': None,
            'updated_at': None,
            'version': '1.0',
            'language': 'en'
        }
    
    def update_from_analysis(self, analysis_result: Dict[str, Any]) -> None:
        """
        Update CV data from AI analysis result
        
        Args:
            analysis_result: Dictionary containing analyzed CV sections
        """
        try:
            # Update contact information
            if 'contact' in analysis_result and analysis_result['contact']:
                contact_data = analysis_result['contact']
                self.contact.name = contact_data.get('name', '')
                self.contact.title = contact_data.get('title', '')
                self.contact.email = contact_data.get('email', '')
                self.contact.phone = contact_data.get('phone', '')
                self.contact.address = contact_data.get('address', '')
                self.contact.linkedin = contact_data.get('linkedin', '')
                self.contact.github = contact_data.get('github', '')
                self.contact.website = contact_data.get('website', '')
            
            # Update summary
            if 'summary' in analysis_result and analysis_result['summary']:
                self.summary = analysis_result['summary']
            
            # Update experience
            if 'experience' in analysis_result and analysis_result['experience']:
                self.experience.clear()
                for exp_data in analysis_result['experience']:
                    experience = ExperienceEntry(
                        title=exp_data.get('title', ''),
                        company=exp_data.get('company', ''),
                        location=exp_data.get('location', ''),
                        dates=exp_data.get('dates', ''),
                        responsibilities=exp_data.get('responsibilities', []),
                        achievements=exp_data.get('achievements', [])
                    )
                    self.experience.append(experience)
            
            # Update education
            if 'education' in analysis_result and analysis_result['education']:
                self.education.clear()
                for edu_data in analysis_result['education']:
                    education = EducationEntry(
                        degree=edu_data.get('degree', ''),
                        institution=edu_data.get('institution', ''),
                        location=edu_data.get('location', ''),
                        dates=edu_data.get('dates', ''),
                        details=edu_data.get('details', []),
                        gpa=edu_data.get('gpa', ''),
                        honors=edu_data.get('honors', [])
                    )
                    self.education.append(education)
            
            # Update skills
            if 'skills' in analysis_result and analysis_result['skills']:
                skills_data = analysis_result['skills']
                self.skills.technical = skills_data.get('technical', [])
                self.skills.soft = skills_data.get('soft', [])
                self.skills.languages = skills_data.get('languages', [])
                self.skills.certifications = skills_data.get('certifications', [])
            
            # Update metadata
            from datetime import datetime
            self.metadata['updated_at'] = datetime.now().isoformat()
            if not self.metadata['created_at']:
                self.metadata['created_at'] = self.metadata['updated_at']
            
            logger.info("CV data updated from analysis result")
            
        except Exception as e:
            logger.error(f"Failed to update CV data from analysis: {e}")
            raise
    
    def has_content(self) -> bool:
        """
        Check if CV has any meaningful content
        
        Returns:
            True if CV has content, False otherwise
        """
        return (
            bool(self.contact.name or self.contact.email) or
            bool(self.summary) or
            len(self.experience) > 0 or
            len(self.education) > 0 or
            len(self.skills.technical) > 0 or
            len(self.skills.soft) > 0
        )
    
    def get_content_summary(self) -> Dict[str, int]:
        """
        Get summary of content sections
        
        Returns:
            Dictionary with count of items in each section
        """
        return {
            'contact_fields': sum([
                bool(self.contact.name),
                bool(self.contact.email),
                bool(self.contact.phone),
                bool(self.contact.address),
                bool(self.contact.linkedin),
                bool(self.contact.github)
            ]),
            'has_summary': bool(self.summary),
            'experience_entries': len(self.experience),
            'education_entries': len(self.education),
            'technical_skills': len(self.skills.technical),
            'soft_skills': len(self.skills.soft),
            'languages': len(self.skills.languages),
            'certifications': len(self.skills.certifications)
        }
    
    def clear(self) -> None:
        """Clear all CV data"""
        self.contact = ContactInfo()
        self.summary = ""
        self.experience.clear()
        self.education.clear()
        self.skills = SkillsData()
        self.photo_path = ""
        
        # Reset metadata
        from datetime import datetime
        self.metadata = {
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
            'version': '1.0',
            'language': 'en'
        }
        
        logger.info("CV data cleared")
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert CV data to dictionary
        
        Returns:
            Dictionary representation of CV data
        """
        return {
            'contact': asdict(self.contact),
            'summary': self.summary,
            'experience': [asdict(exp) for exp in self.experience],
            'education': [asdict(edu) for edu in self.education],
            'skills': asdict(self.skills),
            'photo_path': self.photo_path,
            'metadata': self.metadata
        }
    
    def from_dict(self, data: Dict[str, Any]) -> None:
        """
        Load CV data from dictionary
        
        Args:
            data: Dictionary containing CV data
        """
        try:
            # Load contact info
            if 'contact' in data:
                contact_data = data['contact']
                self.contact = ContactInfo(**contact_data)
            
            # Load summary
            self.summary = data.get('summary', '')
            
            # Load experience
            if 'experience' in data:
                self.experience = [
                    ExperienceEntry(**exp_data) 
                    for exp_data in data['experience']
                ]
            
            # Load education
            if 'education' in data:
                self.education = [
                    EducationEntry(**edu_data) 
                    for edu_data in data['education']
                ]
            
            # Load skills
            if 'skills' in data:
                self.skills = SkillsData(**data['skills'])
            
            # Load other fields
            self.photo_path = data.get('photo_path', '')
            self.metadata = data.get('metadata', self.metadata)
            
            logger.info("CV data loaded from dictionary")
            
        except Exception as e:
            logger.error(f"Failed to load CV data from dictionary: {e}")
            raise
    
    def save_to_file(self, file_path: str) -> None:
        """
        Save CV data to JSON file
        
        Args:
            file_path: Path where to save the file
        """
        try:
            data = self.to_dict()
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"CV data saved to {file_path}")
            
        except Exception as e:
            logger.error(f"Failed to save CV data to {file_path}: {e}")
            raise
    
    def load_from_file(self, file_path: str) -> None:
        """
        Load CV data from JSON file
        
        Args:
            file_path: Path to the file to load
        """
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.from_dict(data)
            logger.info(f"CV data loaded from {file_path}")
            
        except Exception as e:
            logger.error(f"Failed to load CV data from {file_path}: {e}")
            raise
    
    def validate(self) -> Dict[str, List[str]]:
        """
        Validate CV data and return any issues found
        
        Returns:
            Dictionary with validation warnings and errors
        """
        warnings = []
        errors = []
        
        # Contact validation
        if not self.contact.name:
            warnings.append("Name is missing")
        if not self.contact.email:
            warnings.append("Email is missing")
        
        # Summary validation
        if not self.summary:
            warnings.append("Professional summary is missing")
        elif len(self.summary.split()) < 10:
            warnings.append("Summary is very short (less than 10 words)")
        
        # Experience validation
        if not self.experience:
            warnings.append("No work experience entries")
        else:
            for i, exp in enumerate(self.experience):
                if not exp.title:
                    errors.append(f"Experience entry {i+1}: Job title is missing")
                if not exp.company:
                    warnings.append(f"Experience entry {i+1}: Company name is missing")
                if not exp.dates:
                    warnings.append(f"Experience entry {i+1}: Dates are missing")
        
        # Education validation
        if not self.education:
            warnings.append("No education entries")
        
        # Skills validation
        if not self.skills.technical and not self.skills.soft:
            warnings.append("No skills listed")
        
        return {
            'warnings': warnings,
            'errors': errors
        }
    
    def get_years_of_experience(self) -> int:
        """
        Calculate total years of experience from experience entries
        
        Returns:
            Estimated years of experience
        """
        import re
        from datetime import datetime
        
        total_years = 0
        current_year = datetime.now().year
        
        for exp in self.experience:
            if not exp.dates:
                continue
            
            # Try to extract years from date strings
            years = re.findall(r'\b(19|20)\d{2}\b', exp.dates)
            
            if len(years) >= 2:
                start_year = int(years[0])
                end_year = int(years[-1])
                total_years += max(0, end_year - start_year)
            elif len(years) == 1:
                # If only one year and it mentions "present" or similar
                if any(word in exp.dates.lower() for word in ['present', 'current', 'now']):
                    start_year = int(years[0])
                    total_years += max(0, current_year - start_year)
        
        return total_years
    
    def get_primary_skills(self, limit: int = 5) -> List[str]:
        """
        Get primary skills (combination of technical and soft skills)
        
        Args:
            limit: Maximum number of skills to return
            
        Returns:
            List of primary skills
        """
        # Prioritize technical skills, then add soft skills
        primary_skills = []
        
        # Add technical skills first
        primary_skills.extend(self.skills.technical[:limit])
        
        # Fill remaining slots with soft skills
        remaining = limit - len(primary_skills)
        if remaining > 0:
            primary_skills.extend(self.skills.soft[:remaining])
        
        return primary_skills[:limit]
