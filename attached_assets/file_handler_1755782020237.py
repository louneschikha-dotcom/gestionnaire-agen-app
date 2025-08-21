"""
File handling utilities for reading various file formats
"""

import logging
import os
from typing import Optional
from docx import Document
import docx2txt

logger = logging.getLogger(__name__)

class FileHandler:
    """Handles reading of various file formats for CV import"""
    
    def __init__(self):
        self.supported_formats = ['.txt', '.docx']
    
    def read_file(self, file_path: str) -> str:
        """
        Read content from file based on file extension
        
        Args:
            file_path: Path to the file to read
            
        Returns:
            String content of the file
            
        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file format is not supported
            Exception: For other reading errors
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Get file extension
        _, ext = os.path.splitext(file_path.lower())
        
        if ext not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {ext}. Supported formats: {', '.join(self.supported_formats)}")
        
        try:
            if ext == '.txt':
                return self.read_txt_file(file_path)
            elif ext == '.docx':
                return self.read_docx_file(file_path)
            else:
                raise ValueError(f"Handler for {ext} not implemented")
                
        except Exception as e:
            logger.error(f"Error reading file {file_path}: {e}")
            raise
    
    def read_txt_file(self, file_path: str) -> str:
        """
        Read plain text file
        
        Args:
            file_path: Path to the .txt file
            
        Returns:
            File content as string
        """
        try:
            # Try different encodings
            encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
            
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as file:
                        content = file.read()
                        logger.info(f"Successfully read .txt file with {encoding} encoding")
                        return content
                except UnicodeDecodeError:
                    continue
            
            # If all encodings fail, try with errors='ignore'
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
                logger.warning(f"Read .txt file with some character encoding errors ignored")
                return content
                
        except Exception as e:
            logger.error(f"Failed to read .txt file {file_path}: {e}")
            raise Exception(f"Could not read text file: {str(e)}")
    
    def read_docx_file(self, file_path: str) -> str:
        """
        Read Microsoft Word (.docx) file
        
        Args:
            file_path: Path to the .docx file
            
        Returns:
            Extracted text content as string
        """
        try:
            # Method 1: Try using docx2txt (simpler and more reliable for text extraction)
            try:
                content = docx2txt.process(file_path)
                if content and content.strip():
                    logger.info("Successfully extracted text using docx2txt")
                    return content
            except Exception as e:
                logger.warning(f"docx2txt failed: {e}, trying python-docx")
            
            # Method 2: Use python-docx as fallback
            try:
                doc = Document(file_path)
                paragraphs = []
                
                # Extract text from paragraphs
                for paragraph in doc.paragraphs:
                    if paragraph.text.strip():
                        paragraphs.append(paragraph.text)
                
                # Extract text from tables
                for table in doc.tables:
                    for row in table.rows:
                        row_text = []
                        for cell in row.cells:
                            if cell.text.strip():
                                row_text.append(cell.text.strip())
                        if row_text:
                            paragraphs.append(' | '.join(row_text))
                
                content = '\n'.join(paragraphs)
                
                if content and content.strip():
                    logger.info("Successfully extracted text using python-docx")
                    return content
                else:
                    raise ValueError("No readable text content found in document")
                    
            except Exception as e:
                logger.error(f"python-docx failed: {e}")
                raise
                
        except Exception as e:
            logger.error(f"Failed to read .docx file {file_path}: {e}")
            raise Exception(f"Could not read Word document: {str(e)}")
    
    def is_supported_format(self, file_path: str) -> bool:
        """
        Check if file format is supported
        
        Args:
            file_path: Path to the file
            
        Returns:
            True if format is supported, False otherwise
        """
        _, ext = os.path.splitext(file_path.lower())
        return ext in self.supported_formats
    
    def get_supported_formats(self) -> list:
        """
        Get list of supported file formats
        
        Returns:
            List of supported file extensions
        """
        return self.supported_formats.copy()
    
    def validate_file(self, file_path: str) -> dict:
        """
        Validate file and return information about it
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary with file validation information
        """
        result = {
            'exists': False,
            'supported': False,
            'readable': False,
            'size': 0,
            'format': None,
            'error': None
        }
        
        try:
            # Check if file exists
            if not os.path.exists(file_path):
                result['error'] = "File does not exist"
                return result
            
            result['exists'] = True
            
            # Get file info
            stat = os.stat(file_path)
            result['size'] = stat.st_size
            
            # Check format
            _, ext = os.path.splitext(file_path.lower())
            result['format'] = ext
            result['supported'] = ext in self.supported_formats
            
            if not result['supported']:
                result['error'] = f"Unsupported file format: {ext}"
                return result
            
            # Check if readable (try to read small portion)
            try:
                if ext == '.txt':
                    with open(file_path, 'r', encoding='utf-8') as f:
                        f.read(100)  # Read first 100 chars
                elif ext == '.docx':
                    doc = Document(file_path)
                    # Just try to access the document structure
                    len(doc.paragraphs)
                
                result['readable'] = True
                
            except Exception as e:
                result['error'] = f"File not readable: {str(e)}"
                
        except Exception as e:
            result['error'] = f"Validation error: {str(e)}"
        
        return result
    
    def get_file_info(self, file_path: str) -> Optional[dict]:
        """
        Get detailed information about a file
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary with file information or None if file doesn't exist
        """
        if not os.path.exists(file_path):
            return None
        
        try:
            stat = os.stat(file_path)
            _, ext = os.path.splitext(file_path)
            filename = os.path.basename(file_path)
            
            return {
                'filename': filename,
                'path': file_path,
                'size': stat.st_size,
                'size_mb': round(stat.st_size / (1024 * 1024), 2),
                'extension': ext,
                'supported': self.is_supported_format(file_path),
                'modified': stat.st_mtime
            }
            
        except Exception as e:
            logger.error(f"Error getting file info for {file_path}: {e}")
            return None
