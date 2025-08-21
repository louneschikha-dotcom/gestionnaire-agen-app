"""
CVGeniusAI - Desktop CV Generation Application
Main entry point for the application
"""

import sys
import os
import logging
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from ui.main_window import MainWindow

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('cvgenius.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class CVGeniusApplication(QApplication):
    """Main application class"""
    
    def __init__(self, argv):
        super().__init__(argv)
        self.setApplicationName("CVGeniusAI")
        self.setApplicationVersion("1.0.0")
        self.setOrganizationName("CVGenius")
        
        # Set application icon if available
        try:
            self.setWindowIcon(QIcon("assets/icon.png"))
        except:
            pass
        
        # Apply global styles
        self.load_styles()
        
        # Create main window
        self.main_window = MainWindow()
        self.main_window.show()
    
    def load_styles(self):
        """Load application stylesheet"""
        try:
            with open("styles/app_styles.qss", "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            logger.warning(f"Could not load styles: {e}")

def main():
    """Main function"""
    try:
        # Enable high DPI scaling
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
        
        app = CVGeniusApplication(sys.argv)
        return app.exec()
    
    except Exception as e:
        logger.error(f"Application failed to start: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
