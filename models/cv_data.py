"""
CV Data Models
Data structures for storing CV information
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

@dataclass
class ContactInfo:
    """Contact information data"""
    full_name: str = ""
    professional_title: str = ""
    email: str = ""
    phone: str = ""
    address: str = ""
    linkedin_url: str = ""
    website_url: str = ""
    github_url: str = ""
    other_links: Dict[str, str] = field(default_factory=dict)
    
    def has_content(self) -> bool:
        """Check if contact info has any content"""
        return bool(self.full_name or self.email or self.phone)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'full_name': self.full_name,
            'professional_title': self.professional_title,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'linkedin_url': self.linkedin_url,
            'website_url': self.website_url,
            'github_url': self.github_url,
            'other_links': self.other_links
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ContactInfo':
        """Create from dictionary"""
        return cls(
            full_name=data.get('full_name', ''),
            professional_title=data.get('professional_title', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            address=data.get('address', ''),
            linkedin_url=data.get('linkedin_url', ''),
            website_url=data.get('website_url', ''),
            github_url=data.get('github_url', ''),
            other_links=data.get('other_links', {})
        )

@dataclass
class ExperienceEntry:
    """Work experience entry data"""
    job_title: str = ""
    company_name: str = ""
    location: str = ""
    start_date: str = ""
    end_date: str = ""
    is_current: bool = False
    description: str = ""
    responsibilities: List[str] = field(default_factory=list)
    achievements: List[str] = field(default_factory=list)
    technologies: List[str] = field(default_factory=list)
    
    def has_content(self) -> bool:
        """Check if experience entry has any content"""
        return bool(self.job_title or self.company_name)
    
    def get_date_range(self) -> str:
        """Get formatted date range"""
        if not self.start_date:
            return ""
        
        end = "Present" if self.is_current else self.end_date
        if not end:
            return self.start_date
        
        return f"{self.start_date} - {end}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'job_title': self.job_title,
            'company_name': self.company_name,
            'location': self.location,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'is_current': self.is_current,
            'description': self.description,
            'responsibilities': self.responsibilities,
            'achievements': self.achievements,
            'technologies': self.technologies
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ExperienceEntry':
        """Create from dictionary"""
        return cls(
            job_title=data.get('job_title', ''),
            company_name=data.get('company_name', ''),
            location=data.get('location', ''),
            start_date=data.get('start_date', ''),
            end_date=data.get('end_date', ''),
            is_current=data.get('is_current', False),
            description=data.get('description', ''),
            responsibilities=data.get('responsibilities', []),
            achievements=data.get('achievements', []),
            technologies=data.get('technologies', [])
        )

@dataclass
class EducationEntry:
    """Education entry data"""
    degree: str = ""
    field_of_study: str = ""
    institution: str = ""
    location: str = ""
    start_date: str = ""
    end_date: str = ""
    is_current: bool = False
    gpa: str = ""
    description: str = ""
    achievements: List[str] = field(default_factory=list)
    relevant_courses: List[str] = field(default_factory=list)
    
    def has_content(self) -> bool:
        """Check if education entry has any content"""
        return bool(self.degree or self.institution)
    
    def get_date_range(self) -> str:
        """Get formatted date range"""
        if not self.start_date:
            return ""
        
        end = "Present" if self.is_current else self.end_date
        if not end:
            return self.start_date
        
        return f"{self.start_date} - {end}"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'degree': self.degree,
            'field_of_study': self.field_of_study,
            'institution': self.institution,
            'location': self.location,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'is_current': self.is_current,
            'gpa': self.gpa,
            'description': self.description,
            'achievements': self.achievements,
            'relevant_courses': self.relevant_courses
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'EducationEntry':
        """Create from dictionary"""
        return cls(
            degree=data.get('degree', ''),
            field_of_study=data.get('field_of_study', ''),
            institution=data.get('institution', ''),
            location=data.get('location', ''),
            start_date=data.get('start_date', ''),
            end_date=data.get('end_date', ''),
            is_current=data.get('is_current', False),
            gpa=data.get('gpa', ''),
            description=data.get('description', ''),
            achievements=data.get('achievements', []),
            relevant_courses=data.get('relevant_courses', [])
        )

@dataclass
class Skill:
    """Individual skill data"""
    name: str = ""
    level: str = ""  # Beginner, Intermediate, Advanced, Expert
    category: str = ""  # Technical, Language, Soft, etc.
    years_experience: Optional[int] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'name': self.name,
            'level': self.level,
            'category': self.category,
            'years_experience': self.years_experience
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Skill':
        """Create from dictionary"""
        return cls(
            name=data.get('name', ''),
            level=data.get('level', ''),
            category=data.get('category', ''),
            years_experience=data.get('years_experience')
        )

@dataclass
class SkillsData:
    """Skills data container"""
    technical_skills: List[Skill] = field(default_factory=list)
    soft_skills: List[Skill] = field(default_factory=list)
    languages: List[Skill] = field(default_factory=list)
    certifications: List[str] = field(default_factory=list)
    
    def has_content(self) -> bool:
        """Check if skills data has any content"""
        return bool(
            self.technical_skills or 
            self.soft_skills or 
            self.languages or 
            self.certifications
        )
    
    def get_all_skills(self) -> List[Skill]:
        """Get all skills combined"""
        return self.technical_skills + self.soft_skills + self.languages
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'technical_skills': [skill.to_dict() for skill in self.technical_skills],
            'soft_skills': [skill.to_dict() for skill in self.soft_skills],
            'languages': [skill.to_dict() for skill in self.languages],
            'certifications': self.certifications
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SkillsData':
        """Create from dictionary"""
        return cls(
            technical_skills=[Skill.from_dict(skill) for skill in data.get('technical_skills', [])],
            soft_skills=[Skill.from_dict(skill) for skill in data.get('soft_skills', [])],
            languages=[Skill.from_dict(skill) for skill in data.get('languages', [])],
            certifications=data.get('certifications', [])
        )

@dataclass
class ProjectEntry:
    """Project entry data"""
    name: str = ""
    description: str = ""
    technologies: List[str] = field(default_factory=list)
    url: str = ""
    github_url: str = ""
    start_date: str = ""
    end_date: str = ""
    achievements: List[str] = field(default_factory=list)
    
    def has_content(self) -> bool:
        """Check if project entry has any content"""
        return bool(self.name or self.description)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'name': self.name,
            'description': self.description,
            'technologies': self.technologies,
            'url': self.url,
            'github_url': self.github_url,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'achievements': self.achievements
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ProjectEntry':
        """Create from dictionary"""
        return cls(
            name=data.get('name', ''),
            description=data.get('description', ''),
            technologies=data.get('technologies', []),
            url=data.get('url', ''),
            github_url=data.get('github_url', ''),
            start_date=data.get('start_date', ''),
            end_date=data.get('end_date', ''),
            achievements=data.get('achievements', [])
        )

@dataclass
class CVData:
    """Main CV data container"""
    contact_info: ContactInfo = field(default_factory=ContactInfo)
    professional_summary: str = ""
    experience_entries: List[ExperienceEntry] = field(default_factory=list)
    education_entries: List[EducationEntry] = field(default_factory=list)
    skills_data: SkillsData = field(default_factory=SkillsData)
    project_entries: List[ProjectEntry] = field(default_factory=list)
    additional_sections: Dict[str, List[str]] = field(default_factory=dict)
    
    # Metadata
    template_name: str = "minimal"
    template_settings: Dict[str, Any] = field(default_factory=dict)
    last_modified: Optional[datetime] = None
    
    def has_content(self) -> bool:
        """Check if CV has any meaningful content"""
        return (
            self.contact_info.has_content() or
            bool(self.professional_summary.strip()) or
            any(exp.has_content() for exp in self.experience_entries) or
            any(edu.has_content() for edu in self.education_entries) or
            self.skills_data.has_content() or
            any(proj.has_content() for proj in self.project_entries)
        )
    
    def get_content_summary(self) -> Dict[str, int]:
        """Get summary of content sections"""
        return {
            'experience_count': len([exp for exp in self.experience_entries if exp.has_content()]),
            'education_count': len([edu for edu in self.education_entries if edu.has_content()]),
            'skills_count': len(self.skills_data.get_all_skills()),
            'projects_count': len([proj for proj in self.project_entries if proj.has_content()]),
            'has_contact': self.contact_info.has_content(),
            'has_summary': bool(self.professional_summary.strip())
        }
    
    def validate(self) -> List[str]:
        """Validate CV data and return list of issues"""
        issues = []
        
        if not self.contact_info.full_name.strip():
            issues.append("Full name is required")
        
        if not self.contact_info.email.strip():
            issues.append("Email address is required")
        
        if not self.professional_summary.strip():
            issues.append("Professional summary is recommended")
        
        if not any(exp.has_content() for exp in self.experience_entries):
            issues.append("At least one work experience entry is recommended")
        
        return issues
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'contact_info': self.contact_info.to_dict(),
            'professional_summary': self.professional_summary,
            'experience_entries': [exp.to_dict() for exp in self.experience_entries],
            'education_entries': [edu.to_dict() for edu in self.education_entries],
            'skills_data': self.skills_data.to_dict(),
            'project_entries': [proj.to_dict() for proj in self.project_entries],
            'additional_sections': self.additional_sections,
            'template_name': self.template_name,
            'template_settings': self.template_settings,
            'last_modified': self.last_modified.isoformat() if self.last_modified else None
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CVData':
        """Create from dictionary"""
        last_modified = None
        if data.get('last_modified'):
            try:
                last_modified = datetime.fromisoformat(data['last_modified'])
            except (ValueError, TypeError):
                logger.warning("Invalid last_modified date format")
        
        return cls(
            contact_info=ContactInfo.from_dict(data.get('contact_info', {})),
            professional_summary=data.get('professional_summary', ''),
            experience_entries=[ExperienceEntry.from_dict(exp) for exp in data.get('experience_entries', [])],
            education_entries=[EducationEntry.from_dict(edu) for edu in data.get('education_entries', [])],
            skills_data=SkillsData.from_dict(data.get('skills_data', {})),
            project_entries=[ProjectEntry.from_dict(proj) for proj in data.get('project_entries', [])],
            additional_sections=data.get('additional_sections', {}),
            template_name=data.get('template_name', 'minimal'),
            template_settings=data.get('template_settings', {}),
            last_modified=last_modified
        )
    
    def update_modification_time(self):
        """Update last modification time"""
        self.last_modified = datetime.now()
    
    def clone(self) -> 'CVData':
        """Create a deep copy of CV data"""
        return CVData.from_dict(self.to_dict())
