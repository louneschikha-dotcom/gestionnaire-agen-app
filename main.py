#!/usr/bin/env python3
"""
CVGenius Pro - Professional CV Generation and Editing Application
Main entry point for the desktop application
"""

import sys
import os
import logging
from pathlib import Path
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt, QDir
from PySide6.QtGui import QIcon

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from app import CVGeniusApp
from utils.config_manager import ConfigManager
from utils.theme_manager import ThemeManager

def setup_logging():
    """Setup application logging"""
    log_dir = project_root / "logs"
    log_dir.mkdir(exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_dir / "cvgenius.log"),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Suppress Qt logging noise
    logging.getLogger("PySide6").setLevel(logging.WARNING)

def setup_directories():
    """Create necessary application directories"""
    directories = [
        project_root / "data" / "profiles",
        project_root / "data" / "exports",
        project_root / "data" / "backups",
        project_root / "logs"
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

def main():
    """Main application entry point"""
    # Setup logging first
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info("Starting CVGenius Pro application...")
    
    # Create Qt Application
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    app = QApplication(sys.argv)
    app.setApplicationName("CVGenius Pro")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("CVGenius")
    app.setOrganizationDomain("cvgenius.pro")
    
    # Set application icon
    try:
        app_icon = QIcon()
        # Create a simple icon using built-in resources
        app.setWindowIcon(app_icon)
    except Exception as e:
        logger.warning(f"Could not set application icon: {e}")
    
    try:
        # Setup directories
        setup_directories()
        
        # Initialize configuration
        config_manager = ConfigManager()
        config_manager.load_config()
        
        # Initialize theme manager
        theme_manager = ThemeManager()
        theme_manager.apply_theme(config_manager.get_setting("appearance.theme", "light"))
        
        # Create and show main application
        cvgenius_app = CVGeniusApp()
        cvgenius_app.show()
        
        logger.info("CVGenius Pro started successfully")
        
        # Run application
        exit_code = app.exec()
        
        logger.info(f"CVGenius Pro exiting with code: {exit_code}")
        return exit_code
        
    except Exception as e:
        logger.error(f"Failed to start CVGenius Pro: {e}", exc_info=True)
        return 1

if __name__ == "__main__":
    sys.exit(main())
