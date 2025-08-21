"""
CVGenius Pro Application
Main application class that orchestrates all components
"""

import logging
from pathlib import Path
from PySide6.QtWidgets import QMainWindow, QMessageBox, QStatusBar
from PySide6.QtCore import Qt, QTimer, Signal, QThread
from PySide6.QtGui import QAction, QKeySequence

from ui.main_window import MainWindow
from core.ai_processor import AIProcessor
from core.profile_manager import ProfileManager
from utils.config_manager import ConfigManager
from utils.theme_manager import ThemeManager
from models.cv_data import CVData

logger = logging.getLogger(__name__)

class CVGeniusApp(QMainWindow):
    """Main application class"""
    
    # Signals
    profile_changed = Signal(object)
    theme_changed = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CVGenius Pro - Professional CV Generator")
        self.setMinimumSize(1200, 800)
        self.resize(1400, 900)
        
        # Initialize managers
        self.config_manager = ConfigManager()
        self.theme_manager = ThemeManager()
        self.profile_manager = ProfileManager()
        self.ai_processor = AIProcessor()
        
        # Current state
        self.current_profile = None
        self.current_cv_data = None
        self.is_modified = False
        
        # Setup UI
        self.setup_ui()
        self.setup_menu_bar()
        self.setup_status_bar()
        self.setup_shortcuts()
        self.connect_signals()
        
        # Auto-save timer
        self.auto_save_timer = QTimer()
        self.auto_save_timer.timeout.connect(self.auto_save)
        self.auto_save_timer.start(30000)  # Auto-save every 30 seconds
        
        logger.info("CVGenius Pro application initialized")
    
    def setup_ui(self):
        """Setup the main user interface"""
        self.main_window = MainWindow()
        self.setCentralWidget(self.main_window)
        
        # Apply saved window geometry
        geometry = self.config_manager.get_setting("window.geometry")
        if geometry:
            self.restoreGeometry(geometry)
            
        # Apply saved window state
        window_state = self.config_manager.get_setting("window.state")
        if window_state:
            self.restoreState(window_state)
    
    def setup_menu_bar(self):
        """Setup application menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        new_action = QAction("&New Profile", self)
        new_action.setShortcut(QKeySequence.New)
        new_action.triggered.connect(self.new_profile)
        file_menu.addAction(new_action)
        
        open_action = QAction("&Open Profile", self)
        open_action.setShortcut(QKeySequence.Open)
        open_action.triggered.connect(self.open_profile)
        file_menu.addAction(open_action)
        
        save_action = QAction("&Save Profile", self)
        save_action.setShortcut(QKeySequence.Save)
        save_action.triggered.connect(self.save_profile)
        file_menu.addAction(save_action)
        
        save_as_action = QAction("Save &As...", self)
        save_as_action.setShortcut(QKeySequence.SaveAs)
        save_as_action.triggered.connect(self.save_profile_as)
        file_menu.addAction(save_as_action)
        
        file_menu.addSeparator()
        
        import_action = QAction("&Import CV...", self)
        import_action.triggered.connect(self.import_cv)
        file_menu.addAction(import_action)
        
        export_action = QAction("&Export CV...", self)
        export_action.setShortcut(QKeySequence("Ctrl+E"))
        export_action.triggered.connect(self.export_cv)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut(QKeySequence.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit menu
        edit_menu = menubar.addMenu("&Edit")
        
        undo_action = QAction("&Undo", self)
        undo_action.setShortcut(QKeySequence.Undo)
        undo_action.triggered.connect(self.main_window.undo_last_change)
        edit_menu.addAction(undo_action)
        
        redo_action = QAction("&Redo", self)
        redo_action.setShortcut(QKeySequence.Redo)
        redo_action.triggered.connect(self.main_window.redo_last_change)
        edit_menu.addAction(redo_action)
        
        edit_menu.addSeparator()
        
        settings_action = QAction("&Settings", self)
        settings_action.setShortcut(QKeySequence.Preferences)
        settings_action.triggered.connect(self.show_settings)
        edit_menu.addAction(settings_action)
        
        # View menu
        view_menu = menubar.addMenu("&View")
        
        toggle_preview_action = QAction("Toggle &Preview", self)
        toggle_preview_action.setShortcut(QKeySequence("F11"))
        toggle_preview_action.triggered.connect(self.main_window.toggle_preview_panel)
        view_menu.addAction(toggle_preview_action)
        
        zoom_in_action = QAction("Zoom &In", self)
        zoom_in_action.setShortcut(QKeySequence.ZoomIn)
        zoom_in_action.triggered.connect(self.main_window.zoom_in_preview)
        view_menu.addAction(zoom_in_action)
        
        zoom_out_action = QAction("Zoom &Out", self)
        zoom_out_action.setShortcut(QKeySequence.ZoomOut)
        zoom_out_action.triggered.connect(self.main_window.zoom_out_preview)
        view_menu.addAction(zoom_out_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("&Tools")
        
        ai_process_action = QAction("&AI Process Text", self)
        ai_process_action.setShortcut(QKeySequence("Ctrl+Shift+P"))
        ai_process_action.triggered.connect(self.main_window.process_with_ai)
        tools_menu.addAction(ai_process_action)
        
        spell_check_action = QAction("&Spell Check", self)
        spell_check_action.setShortcut(QKeySequence("F7"))
        spell_check_action.triggered.connect(self.spell_check)
        tools_menu.addAction(spell_check_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_status_bar(self):
        """Setup application status bar"""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        # Current profile label
        self.profile_label = self.status_bar.addPermanentWidget(self.create_status_label("No Profile"))
        
        # Modification indicator
        self.modified_label = self.status_bar.addPermanentWidget(self.create_status_label(""))
        
        # Ready message
        self.status_bar.showMessage("Ready")
    
    def create_status_label(self, text):
        """Create a status bar label"""
        from PySide6.QtWidgets import QLabel
        label = QLabel(text)
        label.setStyleSheet("padding: 2px 8px;")
        return label
    
    def setup_shortcuts(self):
        """Setup additional keyboard shortcuts"""
        pass
    
    def connect_signals(self):
        """Connect application signals"""
        # Connect main window signals
        self.main_window.cv_data_changed.connect(self.on_cv_data_changed)
        self.main_window.status_message.connect(self.status_bar.showMessage)
        
        # Connect profile manager signals
        self.profile_manager.profile_loaded.connect(self.on_profile_loaded)
        self.profile_manager.profile_saved.connect(self.on_profile_saved)
    
    def new_profile(self):
        """Create a new CV profile"""
        if self.check_unsaved_changes():
            self.current_profile = None
            self.current_cv_data = CVData()
            self.is_modified = False
            self.main_window.set_cv_data(self.current_cv_data)
            self.update_status()
            self.status_bar.showMessage("New profile created")
    
    def open_profile(self):
        """Open an existing CV profile"""
        if self.check_unsaved_changes():
            from ui.dialogs.profile_dialog import ProfileDialog
            dialog = ProfileDialog(self, mode="open")
            if dialog.exec() == dialog.Accepted:
                profile_path = dialog.selected_profile_path
                if profile_path:
                    self.load_profile(profile_path)
    
    def load_profile(self, profile_path):
        """Load a CV profile from file"""
        try:
            profile_data = self.profile_manager.load_profile(profile_path)
            self.current_profile = profile_path
            self.current_cv_data = profile_data.cv_data
            self.is_modified = False
            self.main_window.set_cv_data(self.current_cv_data)
            self.update_status()
            self.status_bar.showMessage(f"Profile loaded: {Path(profile_path).name}")
            logger.info(f"Loaded profile: {profile_path}")
        except Exception as e:
            logger.error(f"Failed to load profile: {e}")
            QMessageBox.critical(self, "Error", f"Failed to load profile:\n{str(e)}")
    
    def save_profile(self):
        """Save current CV profile"""
        if not self.current_profile:
            self.save_profile_as()
        else:
            self.save_profile_to_path(self.current_profile)
    
    def save_profile_as(self):
        """Save CV profile with new name"""
        from ui.dialogs.profile_dialog import ProfileDialog
        dialog = ProfileDialog(self, mode="save")
        if dialog.exec() == dialog.Accepted:
            profile_path = dialog.selected_profile_path
            if profile_path:
                self.save_profile_to_path(profile_path)
                self.current_profile = profile_path
    
    def save_profile_to_path(self, profile_path):
        """Save CV profile to specific path"""
        try:
            from models.profile_data import ProfileData
            profile_data = ProfileData(
                name=Path(profile_path).stem,
                cv_data=self.current_cv_data or CVData(),
                created_at=None,
                modified_at=None
            )
            self.profile_manager.save_profile(profile_path, profile_data)
            self.is_modified = False
            self.update_status()
            self.status_bar.showMessage(f"Profile saved: {Path(profile_path).name}")
            logger.info(f"Saved profile: {profile_path}")
        except Exception as e:
            logger.error(f"Failed to save profile: {e}")
            QMessageBox.critical(self, "Error", f"Failed to save profile:\n{str(e)}")
    
    def import_cv(self):
        """Import CV from external file"""
        self.main_window.import_cv_file()
    
    def export_cv(self):
        """Export CV to various formats"""
        if not self.current_cv_data or not self.current_cv_data.has_content():
            QMessageBox.warning(self, "Warning", "No CV content to export. Please create or load a CV first.")
            return
        
        from ui.dialogs.export_dialog import ExportDialog
        dialog = ExportDialog(self, self.current_cv_data)
        dialog.exec()
    
    def show_settings(self):
        """Show application settings dialog"""
        from ui.dialogs.settings_dialog import SettingsDialog
        dialog = SettingsDialog(self)
        if dialog.exec() == dialog.Accepted:
            # Apply new settings
            self.apply_settings()
    
    def apply_settings(self):
        """Apply current settings"""
        # Apply theme
        theme = self.config_manager.get_setting("appearance.theme", "light")
        self.theme_manager.apply_theme(theme)
        self.theme_changed.emit(theme)
    
    def spell_check(self):
        """Run spell check on CV content"""
        self.status_bar.showMessage("Spell check not implemented yet")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
        <h2>CVGenius Pro</h2>
        <p>Version 1.0.0</p>
        <p>Professional CV Generation and Editing Application</p>
        <p>Built with Python and PySide6</p>
        <p>© 2025 CVGenius</p>
        """
        QMessageBox.about(self, "About CVGenius Pro", about_text)
    
    def auto_save(self):
        """Auto-save current profile if modified"""
        if self.is_modified and self.current_profile and self.current_cv_data:
            self.save_profile_to_path(self.current_profile)
            logger.debug("Auto-saved profile")
    
    def check_unsaved_changes(self):
        """Check for unsaved changes and prompt user"""
        if self.is_modified:
            reply = QMessageBox.question(
                self,
                "Unsaved Changes",
                "You have unsaved changes. Do you want to continue without saving?",
                QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel,
                QMessageBox.Cancel
            )
            
            if reply == QMessageBox.Cancel:
                return False
            elif reply == QMessageBox.No:
                self.save_profile()
                return not self.is_modified  # Return False if save failed
        
        return True
    
    def on_cv_data_changed(self, cv_data):
        """Handle CV data changes"""
        self.current_cv_data = cv_data
        self.is_modified = True
        self.update_status()
    
    def on_profile_loaded(self, profile_path):
        """Handle profile loaded event"""
        self.update_status()
    
    def on_profile_saved(self, profile_path):
        """Handle profile saved event"""
        self.is_modified = False
        self.update_status()
    
    def update_status(self):
        """Update status bar information"""
        # Update profile name
        if self.current_profile:
            profile_name = Path(self.current_profile).stem
        else:
            profile_name = "Untitled"
        
        self.profile_label.setText(f"Profile: {profile_name}")
        
        # Update modification indicator
        self.modified_label.setText("●" if self.is_modified else "")
    
    def closeEvent(self, event):
        """Handle application close event"""
        if self.check_unsaved_changes():
            # Save window geometry and state
            self.config_manager.set_setting("window.geometry", self.saveGeometry())
            self.config_manager.set_setting("window.state", self.saveState())
            self.config_manager.save_config()
            
            event.accept()
            logger.info("CVGenius Pro application closed")
        else:
            event.ignore()
