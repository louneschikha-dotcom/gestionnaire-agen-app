# CVGenius Pro - AI-Powered Desktop CV Generator

## Overview

CVGenius Pro is a comprehensive desktop application built with PySide6 that transforms unstructured CV text into professionally formatted resumes. The application operates completely offline while leveraging AI-powered text processing to intelligently parse, structure, and format CV content. It provides both automated AI-driven CV generation from raw text and manual editing capabilities with multiple professional templates and export formats.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **GUI Framework**: PySide6 (Qt6 Python bindings) for cross-platform desktop interface
- **Layout System**: Modular widget-based architecture with splitter-based responsive design
- **Widget Hierarchy**: Three-panel layout (navigation, editor, preview) with tabbed interfaces for different editing modes
- **Template System**: Dynamic template previews with real-time rendering and customization
- **Threading Model**: QThread implementation for non-blocking AI processing operations

### Backend Architecture
- **Core Processing Engine**: AIProcessor class orchestrates all AI-powered text analysis and structuring
- **Text Processing Pipeline**: Multi-stage processing including cleaning, parsing, NLP analysis, and data extraction
- **Data Models**: Comprehensive dataclass-based CV data structures with validation and serialization
- **Profile Management**: ProfileManager handles multiple CV profiles with metadata, versioning, and persistence
- **Template Engine**: Pluggable template architecture supporting multiple output formats and styling options

### AI Processing Pipeline
1. **Text Import**: FileHandler supports .txt and .docx with content extraction and validation
2. **Text Normalization**: TextParser performs cleaning, duplicate removal, and whitespace normalization
3. **NLP Analysis**: AIProcessor uses spaCy models for entity recognition, section classification, and content structuring
4. **Data Extraction**: Intelligent parsing of contact info, experience, education, skills, and projects
5. **Validation**: Email and phone validators ensure data quality and format consistency
6. **Template Application**: Dynamic template rendering with customizable styling and layout options

### Design Patterns
- **Model-View Architecture**: Clean separation between CV data models and UI presentation
- **Template Method Pattern**: BaseTemplate defines common template structure with specialized implementations
- **Observer Pattern**: Signal-slot mechanism for component communication and real-time updates
- **Strategy Pattern**: Pluggable exporters for different output formats (PDF, DOCX, LaTeX, JSON, Markdown)
- **Factory Pattern**: TemplateManager creates appropriate template instances based on user selection

### Export System
- **Multi-format Support**: PDF (ReportLab), DOCX (python-docx), LaTeX, JSON, and Markdown export
- **Background Processing**: Threaded export operations with progress tracking
- **Template Integration**: Export formats respect template styling and layout preferences

## External Dependencies

### Core Framework Dependencies
- **PySide6**: Qt6 Python bindings providing the complete desktop GUI framework
- **spaCy**: Natural language processing library with language models (`en_core_web_sm`, `fr_core_news_sm`) for intelligent text analysis

### Document Processing Libraries
- **ReportLab**: Professional PDF generation with advanced typography and layout control
- **python-docx**: Microsoft Word document creation and manipulation for DOCX export
- **docx2txt**: Text extraction from DOCX files for import functionality

### Text Processing Dependencies
- **Regular Expressions**: Built-in `re` module for pattern matching and text parsing
- **Standard Library**: `pathlib`, `json`, `datetime`, and other built-in modules for file operations and data handling