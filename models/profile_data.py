"""
Profile Data Models
Data structures for managing CV profiles
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List
from datetime import datetime
import logging

from .cv_data import CVData

logger = logging.getLogger(__name__)

@dataclass
class ProfileData:
    """CV profile data container"""
    name: str
    cv_data: CVData
    created_at: Optional[datetime] = None
    modified_at: Optional[datetime] = None
    description: str = ""
    tags: List[str] = field(default_factory=list)
    version: str = "1.0"
    
    def __post_init__(self):
        """Initialize timestamps if not provided"""
        now = datetime.now()
        if self.created_at is None:
            self.created_at = now
        if self.modified_at is None:
            self.modified_at = now
    
    def update_modified_time(self):
        """Update modification time"""
        self.modified_at = datetime.now()
        self.cv_data.update_modification_time()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'name': self.name,
            'cv_data': self.cv_data.to_dict(),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'modified_at': self.modified_at.isoformat() if self.modified_at else None,
            'description': self.description,
            'tags': self.tags,
            'version': self.version
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ProfileData':
        """Create from dictionary"""
        created_at = None
        modified_at = None
        
        try:
            if data.get('created_at'):
                created_at = datetime.fromisoformat(data['created_at'])
            if data.get('modified_at'):
                modified_at = datetime.fromisoformat(data['modified_at'])
        except (ValueError, TypeError) as e:
            logger.warning(f"Invalid date format in profile data: {e}")
        
        return cls(
            name=data.get('name', ''),
            cv_data=CVData.from_dict(data.get('cv_data', {})),
            created_at=created_at,
            modified_at=modified_at,
            description=data.get('description', ''),
            tags=data.get('tags', []),
            version=data.get('version', '1.0')
        )
    
    def get_summary(self) -> Dict[str, Any]:
        """Get profile summary information"""
        content_summary = self.cv_data.get_content_summary()
        
        return {
            'name': self.name,
            'description': self.description,
            'tags': self.tags,
            'created_at': self.created_at,
            'modified_at': self.modified_at,
            'template_name': self.cv_data.template_name,
            'has_content': self.cv_data.has_content(),
            'content_summary': content_summary
        }

@dataclass
class ProfileMetadata:
    """Lightweight profile metadata for listing"""
    name: str
    file_path: str
    created_at: Optional[datetime] = None
    modified_at: Optional[datetime] = None
    description: str = ""
    tags: List[str] = field(default_factory=list)
    template_name: str = "minimal"
    file_size: int = 0
    
    @classmethod
    def from_profile_data(cls, profile_data: ProfileData, file_path: str, file_size: int = 0) -> 'ProfileMetadata':
        """Create metadata from full profile data"""
        return cls(
            name=profile_data.name,
            file_path=file_path,
            created_at=profile_data.created_at,
            modified_at=profile_data.modified_at,
            description=profile_data.description,
            tags=profile_data.tags,
            template_name=profile_data.cv_data.template_name,
            file_size=file_size
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'name': self.name,
            'file_path': self.file_path,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'modified_at': self.modified_at.isoformat() if self.modified_at else None,
            'description': self.description,
            'tags': self.tags,
            'template_name': self.template_name,
            'file_size': self.file_size
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ProfileMetadata':
        """Create from dictionary"""
        created_at = None
        modified_at = None
        
        try:
            if data.get('created_at'):
                created_at = datetime.fromisoformat(data['created_at'])
            if data.get('modified_at'):
                modified_at = datetime.fromisoformat(data['modified_at'])
        except (ValueError, TypeError) as e:
            logger.warning(f"Invalid date format in metadata: {e}")
        
        return cls(
            name=data.get('name', ''),
            file_path=data.get('file_path', ''),
            created_at=created_at,
            modified_at=modified_at,
            description=data.get('description', ''),
            tags=data.get('tags', []),
            template_name=data.get('template_name', 'minimal'),
            file_size=data.get('file_size', 0)
        )
