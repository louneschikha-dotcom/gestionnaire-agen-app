"""
Profile Manager
Manages CV profiles - saving, loading, and organizing multiple CV profiles
"""

import logging
import json
import shutil
from pathlib import Path
from typing import List, Optional, Dict, Any
from datetime import datetime

from models.profile_data import ProfileData, ProfileMetadata
from models.cv_data import CVData

logger = logging.getLogger(__name__)

class ProfileManager:
    """Manages CV profiles and their persistence"""
    
    def __init__(self, profiles_dir: str = "data/profiles"):
        self.profiles_dir = Path(profiles_dir)
        self.profiles_dir.mkdir(parents=True, exist_ok=True)
        
        # Metadata cache file
        self.metadata_file = self.profiles_dir / ".metadata.json"
        self._metadata_cache = {}
        
        self.load_metadata_cache()
    
    def save_profile(self, profile_path: str, profile_data: ProfileData) -> bool:
        """
        Save CV profile to file
        
        Args:
            profile_path: Path where to save the profile
            profile_data: Profile data to save
            
        Returns:
            True if successful, False otherwise
        """
        try:
            path = Path(profile_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            
            # Update modification time
            profile_data.update_modified_time()
            
            # Convert to dictionary
            data = profile_data.to_dict()
            
            # Save to JSON file
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            # Update metadata cache
            self.update_metadata_cache(str(path), profile_data)
            
            logger.info(f"Profile saved successfully: {path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to save profile {profile_path}: {e}")
            return False
    
    def load_profile(self, profile_path: str) -> Optional[ProfileData]:
        """
        Load CV profile from file
        
        Args:
            profile_path: Path to the profile file
            
        Returns:
            ProfileData object or None if loading failed
        """
        try:
            path = Path(profile_path)
            
            if not path.exists():
                logger.error(f"Profile file not found: {path}")
                return None
            
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Convert from dictionary
            profile_data = ProfileData.from_dict(data)
            
            logger.info(f"Profile loaded successfully: {path}")
            return profile_data
            
        except Exception as e:
            logger.error(f"Failed to load profile {profile_path}: {e}")
            return None
    
    def list_profiles(self) -> List[ProfileMetadata]:
        """
        List all available CV profiles
        
        Returns:
            List of profile metadata objects
        """
        profiles = []
        
        try:
            # Find all JSON files in profiles directory
            for file_path in self.profiles_dir.glob("*.json"):
                if file_path.name == ".metadata.json":
                    continue
                
                # Try to get metadata from cache first
                metadata = self._metadata_cache.get(str(file_path))
                
                if not metadata:
                    # Load metadata from file
                    metadata = self.load_profile_metadata(file_path)
                    if metadata:
                        self._metadata_cache[str(file_path)] = metadata.to_dict()
                
                if metadata:
                    if isinstance(metadata, dict):
                        metadata = ProfileMetadata.from_dict(metadata)
                    profiles.append(metadata)
            
            # Sort by modification date (newest first)
            profiles.sort(key=lambda p: p.modified_at or datetime.min, reverse=True)
            
        except Exception as e:
            logger.error(f"Failed to list profiles: {e}")
        
        return profiles
    
    def load_profile_metadata(self, file_path: Path) -> Optional[ProfileMetadata]:
        """
        Load profile metadata without loading full profile data
        
        Args:
            file_path: Path to the profile file
            
        Returns:
            ProfileMetadata object or None
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Extract basic metadata
            file_stat = file_path.stat()
            
            metadata = ProfileMetadata(
                name=data.get('name', file_path.stem),
                file_path=str(file_path),
                description=data.get('description', ''),
                tags=data.get('tags', []),
                file_size=file_stat.st_size
            )
            
            # Parse timestamps
            if data.get('created_at'):
                try:
                    metadata.created_at = datetime.fromisoformat(data['created_at'])
                except ValueError:
                    pass
            
            if data.get('modified_at'):
                try:
                    metadata.modified_at = datetime.fromisoformat(data['modified_at'])
                except ValueError:
                    pass
            
            # Get template name from CV data
            cv_data = data.get('cv_data', {})
            metadata.template_name = cv_data.get('template_name', 'minimal')
            
            return metadata
            
        except Exception as e:
            logger.error(f"Failed to load metadata for {file_path}: {e}")
            return None
    
    def delete_profile(self, profile_path: str) -> bool:
        """
        Delete CV profile
        
        Args:
            profile_path: Path to the profile to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            path = Path(profile_path)
            
            if not path.exists():
                logger.warning(f"Profile file not found for deletion: {path}")
                return False
            
            # Create backup before deletion
            backup_dir = self.profiles_dir / ".backups"
            backup_dir.mkdir(exist_ok=True)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = backup_dir / f"{path.stem}_{timestamp}.json"
            
            shutil.copy2(path, backup_path)
            logger.info(f"Profile backed up to: {backup_path}")
            
            # Delete the profile
            path.unlink()
            
            # Remove from metadata cache
            if str(path) in self._metadata_cache:
                del self._metadata_cache[str(path)]
                self.save_metadata_cache()
            
            logger.info(f"Profile deleted successfully: {path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to delete profile {profile_path}: {e}")
            return False
    
    def duplicate_profile(self, source_path: str, new_name: str) -> Optional[str]:
        """
        Duplicate an existing profile
        
        Args:
            source_path: Path to the source profile
            new_name: Name for the new profile
            
        Returns:
            Path to the new profile or None if failed
        """
        try:
            # Load source profile
            source_profile = self.load_profile(source_path)
            if not source_profile:
                logger.error(f"Could not load source profile: {source_path}")
                return None
            
            # Create new profile with updated name and timestamps
            new_profile = ProfileData(
                name=new_name,
                cv_data=source_profile.cv_data.clone(),
                description=f"Copy of {source_profile.name}",
                tags=source_profile.tags.copy()
            )
            
            # Generate new file path
            safe_name = "".join(c for c in new_name if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_name = safe_name.replace(' ', '_')
            
            new_path = self.profiles_dir / f"{safe_name}.json"
            
            # Ensure unique filename
            counter = 1
            while new_path.exists():
                new_path = self.profiles_dir / f"{safe_name}_{counter}.json"
                counter += 1
            
            # Save new profile
            if self.save_profile(str(new_path), new_profile):
                logger.info(f"Profile duplicated: {source_path} -> {new_path}")
                return str(new_path)
            
            return None
            
        except Exception as e:
            logger.error(f"Failed to duplicate profile {source_path}: {e}")
            return None
    
    def import_profile(self, source_file: str) -> Optional[str]:
        """
        Import profile from external file
        
        Args:
            source_file: Path to the source file to import
            
        Returns:
            Path to the imported profile or None if failed
        """
        try:
            source_path = Path(source_file)
            
            if not source_path.exists():
                raise FileNotFoundError(f"Source file not found: {source_file}")
            
            # Generate destination path
            dest_path = self.profiles_dir / source_path.name
            
            # Ensure unique filename
            counter = 1
            while dest_path.exists():
                stem = source_path.stem
                ext = source_path.suffix
                dest_path = self.profiles_dir / f"{stem}_{counter}{ext}"
                counter += 1
            
            # Copy file
            shutil.copy2(source_path, dest_path)
            
            # Validate the imported file
            profile = self.load_profile(str(dest_path))
            if not profile:
                dest_path.unlink()  # Remove invalid file
                raise ValueError("Imported file is not a valid CV profile")
            
            # Update metadata cache
            self.update_metadata_cache(str(dest_path), profile)
            
            logger.info(f"Profile imported: {source_file} -> {dest_path}")
            return str(dest_path)
            
        except Exception as e:
            logger.error(f"Failed to import profile {source_file}: {e}")
            return None
    
    def export_profile(self, profile_path: str, destination: str) -> bool:
        """
        Export profile to external location
        
        Args:
            profile_path: Path to the profile to export
            destination: Destination file path
            
        Returns:
            True if successful, False otherwise
        """
        try:
            source_path = Path(profile_path)
            dest_path = Path(destination)
            
            if not source_path.exists():
                raise FileNotFoundError(f"Profile not found: {profile_path}")
            
            # Create destination directory if needed
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Copy file
            shutil.copy2(source_path, dest_path)
            
            logger.info(f"Profile exported: {profile_path} -> {destination}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to export profile {profile_path}: {e}")
            return False
    
    def search_profiles(self, query: str) -> List[ProfileMetadata]:
        """
        Search profiles by name, description, or tags
        
        Args:
            query: Search query string
            
        Returns:
            List of matching profiles
        """
        if not query.strip():
            return self.list_profiles()
        
        query_lower = query.lower()
        matching_profiles = []
        
        all_profiles = self.list_profiles()
        
        for profile in all_profiles:
            # Search in name
            if query_lower in profile.name.lower():
                matching_profiles.append(profile)
                continue
            
            # Search in description
            if profile.description and query_lower in profile.description.lower():
                matching_profiles.append(profile)
                continue
            
            # Search in tags
            if any(query_lower in tag.lower() for tag in profile.tags):
                matching_profiles.append(profile)
                continue
        
        return matching_profiles
    
    def get_profile_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about stored profiles
        
        Returns:
            Dictionary with profile statistics
        """
        profiles = self.list_profiles()
        
        if not profiles:
            return {
                'total_profiles': 0,
                'total_size_mb': 0,
                'templates_used': {},
                'newest_profile': None,
                'oldest_profile': None
            }
        
        # Calculate statistics
        total_size = sum(p.file_size for p in profiles)
        templates = {}
        
        for profile in profiles:
            template = profile.template_name
            templates[template] = templates.get(template, 0) + 1
        
        newest = max(profiles, key=lambda p: p.modified_at or datetime.min)
        oldest = min(profiles, key=lambda p: p.created_at or datetime.max)
        
        return {
            'total_profiles': len(profiles),
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'templates_used': templates,
            'newest_profile': newest.name,
            'oldest_profile': oldest.name
        }
    
    def load_metadata_cache(self):
        """Load metadata cache from file"""
        try:
            if self.metadata_file.exists():
                with open(self.metadata_file, 'r', encoding='utf-8') as f:
                    self._metadata_cache = json.load(f)
        except Exception as e:
            logger.warning(f"Failed to load metadata cache: {e}")
            self._metadata_cache = {}
    
    def save_metadata_cache(self):
        """Save metadata cache to file"""
        try:
            with open(self.metadata_file, 'w', encoding='utf-8') as f:
                json.dump(self._metadata_cache, f, indent=2)
        except Exception as e:
            logger.warning(f"Failed to save metadata cache: {e}")
    
    def update_metadata_cache(self, profile_path: str, profile_data: ProfileData):
        """Update metadata cache for a profile"""
        try:
            file_stat = Path(profile_path).stat()
            
            metadata = ProfileMetadata.from_profile_data(
                profile_data, 
                profile_path, 
                file_stat.st_size
            )
            
            self._metadata_cache[profile_path] = metadata.to_dict()
            self.save_metadata_cache()
            
        except Exception as e:
            logger.warning(f"Failed to update metadata cache for {profile_path}: {e}")
    
    def cleanup_orphaned_metadata(self):
        """Remove metadata entries for files that no longer exist"""
        try:
            paths_to_remove = []
            
            for cached_path in self._metadata_cache.keys():
                if not Path(cached_path).exists():
                    paths_to_remove.append(cached_path)
            
            for path in paths_to_remove:
                del self._metadata_cache[path]
            
            if paths_to_remove:
                self.save_metadata_cache()
                logger.info(f"Cleaned up {len(paths_to_remove)} orphaned metadata entries")
                
        except Exception as e:
            logger.warning(f"Failed to cleanup orphaned metadata: {e}")
    
    def get_backup_profiles(self) -> List[Path]:
        """Get list of backup profile files"""
        backup_dir = self.profiles_dir / ".backups"
        
        if not backup_dir.exists():
            return []
        
        return list(backup_dir.glob("*.json"))
    
    def restore_from_backup(self, backup_path: str) -> Optional[str]:
        """
        Restore profile from backup
        
        Args:
            backup_path: Path to the backup file
            
        Returns:
            Path to restored profile or None if failed
        """
        try:
            backup_file = Path(backup_path)
            
            if not backup_file.exists():
                raise FileNotFoundError(f"Backup file not found: {backup_path}")
            
            # Generate restore path
            original_name = backup_file.stem.split('_')[0]  # Remove timestamp
            restore_path = self.profiles_dir / f"{original_name}.json"
            
            # Ensure unique filename
            counter = 1
            while restore_path.exists():
                restore_path = self.profiles_dir / f"{original_name}_restored_{counter}.json"
                counter += 1
            
            # Copy backup to main profiles directory
            shutil.copy2(backup_file, restore_path)
            
            # Validate restored profile
            profile = self.load_profile(str(restore_path))
            if not profile:
                restore_path.unlink()
                raise ValueError("Backup file is not a valid CV profile")
            
            logger.info(f"Profile restored from backup: {backup_path} -> {restore_path}")
            return str(restore_path)
            
        except Exception as e:
            logger.error(f"Failed to restore profile from backup {backup_path}: {e}")
            return None
