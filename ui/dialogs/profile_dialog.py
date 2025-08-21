"""
Profile Dialog
Dialog for managing CV profiles (open, save, delete)
"""

import logging
from pathlib import Path
from datetime import datetime
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QListWidget, QListWidgetItem,
    QPushButton, QLabel, QLineEdit, QTextEdit, QMessageBox, QWidget,
    QSplitter, QGroupBox, QFormLayout, QFileDialog, QFrame
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QIcon

from core.profile_manager import ProfileManager
from models.profile_data import ProfileMetadata

logger = logging.getLogger(__name__)

class ProfileListItem(QWidget):
    """Custom widget for profile list items"""
    
    def __init__(self, metadata: ProfileMetadata):
        super().__init__()
        self.metadata = metadata
        self.setup_ui()
    
    def setup_ui(self):
        """Setup item UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(2)
        
        # Profile name
        name_label = QLabel(self.metadata.name)
        name_font = QFont()
        name_font.setPointSize(12)
        name_font.setBold(True)
        name_label.setFont(name_font)
        layout.addWidget(name_label)
        
        # Description
        if self.metadata.description:
            desc_label = QLabel(self.metadata.description)
            desc_label.setStyleSheet("color: #6c757d; font-size: 11px;")
            desc_label.setWordWrap(True)
            layout.addWidget(desc_label)
        
        # Metadata
        meta_layout = QHBoxLayout()
        meta_layout.setContentsMargins(0, 0, 0, 0)
        
        # Template
        template_label = QLabel(f"Template: {self.metadata.template_name.title()}")
        template_label.setStyleSheet("color: #6c757d; font-size: 10px;")
        meta_layout.addWidget(template_label)
        
        meta_layout.addStretch()
        
        # Modified date
        if self.metadata.modified_at:
            date_str = self.metadata.modified_at.strftime("%Y-%m-%d %H:%M")
            date_label = QLabel(f"Modified: {date_str}")
            date_label.setStyleSheet("color: #6c757d; font-size: 10px;")
            meta_layout.addWidget(date_label)
        
        layout.addLayout(meta_layout)
        
        # File size
        if self.metadata.file_size > 0:
            size_kb = self.metadata.file_size / 1024
            size_label = QLabel(f"Size: {size_kb:.1f} KB")
            size_label.setStyleSheet("color: #6c757d; font-size: 10px;")
            layout.addWidget(size_label)

class ProfileDialog(QDialog):
    """Dialog for managing CV profiles"""
    
    def __init__(self, parent=None, mode="open"):
        super().__init__(parent)
        self.mode = mode  # "open" or "save"
        self.profile_manager = ProfileManager()
        self.selected_profile_path = None
        
        self.setWindowTitle(f"{'Open' if mode == 'open' else 'Save'} CV Profile")
        self.setModal(True)
        self.resize(700, 500)
        
        self.setup_ui()
        self.load_profiles()
        
    def setup_ui(self):
        """Setup the user interface"""
        layout = QVBoxLayout(self)
        
        # Create splitter for two-panel layout
        splitter = QSplitter(Qt.Horizontal)
        
        # Left panel - profile list
        self.create_profile_list_panel(splitter)
        
        # Right panel - profile details
        self.create_profile_details_panel(splitter)
        
        splitter.setSizes([400, 300])
        layout.addWidget(splitter)
        
        # Bottom panel - actions
        self.create_action_panel(layout)
        
        # Apply styles
        self.setStyleSheet("""
            QListWidget {
                border: 1px solid #dee2e6;
                border-radius: 4px;
                background-color: white;
                outline: none;
            }
            QListWidget::item {
                border-bottom: 1px solid #f1f3f4;
                padding: 5px;
            }
            QListWidget::item:selected {
                background-color: #e3f2fd;
                border-left: 3px solid #2196f3;
            }
            QListWidget::item:hover {
                background-color: #f5f5f5;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #dee2e6;
                border-radius: 4px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 7px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:disabled {
                background-color: #6c757d;
            }
        """)
    
    def create_profile_list_panel(self, parent):
        """Create profile list panel"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Title
        title_label = QLabel("CV Profiles")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title_label.setFont(title_font)
        layout.addWidget(title_label)
        
        # Search/filter (future enhancement)
        # search_edit = QLineEdit()
        # search_edit.setPlaceholderText("Search profiles...")
        # layout.addWidget(search_edit)
        
        # Profile list
        self.profile_list = QListWidget()
        self.profile_list.itemSelectionChanged.connect(self.on_profile_selected)
        self.profile_list.itemDoubleClicked.connect(self.on_profile_double_clicked)
        layout.addWidget(self.profile_list)
        
        # List actions
        list_actions_layout = QHBoxLayout()
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(self.load_profiles)
        list_actions_layout.addWidget(self.refresh_btn)
        
        if self.mode == "open":
            self.delete_btn = QPushButton("Delete")
            self.delete_btn.setStyleSheet("""
                QPushButton {
                    background-color: #dc3545;
                }
                QPushButton:hover {
                    background-color: #c82333;
                }
            """)
            self.delete_btn.clicked.connect(self.delete_profile)
            self.delete_btn.setEnabled(False)
            list_actions_layout.addWidget(self.delete_btn)
        
        list_actions_layout.addStretch()
        layout.addLayout(list_actions_layout)
        
        parent.addWidget(widget)
    
    def create_profile_details_panel(self, parent):
        """Create profile details panel"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 10, 10, 10)
        
        if self.mode == "save":
            # Save mode - editable fields
            details_group = QGroupBox("Profile Details")
            details_layout = QFormLayout(details_group)
            
            self.name_edit = QLineEdit()
            self.name_edit.setPlaceholderText("Enter profile name...")
            details_layout.addRow("Profile Name:", self.name_edit)
            
            self.description_edit = QTextEdit()
            self.description_edit.setPlaceholderText("Optional description...")
            self.description_edit.setMaximumHeight(80)
            details_layout.addRow("Description:", self.description_edit)
            
            layout.addWidget(details_group)
        else:
            # Open mode - display only
            details_group = QGroupBox("Profile Information")
            details_layout = QVBoxLayout(details_group)
            
            self.details_label = QLabel("Select a profile to view details")
            self.details_label.setStyleSheet("color: #6c757d; font-style: italic;")
            self.details_label.setWordWrap(True)
            self.details_label.setAlignment(Qt.AlignTop)
            details_layout.addWidget(self.details_label)
            
            layout.addWidget(details_group)
        
        # Recent files (for open mode)
        if self.mode == "open":
            recent_group = QGroupBox("Quick Access")
            recent_layout = QVBoxLayout(recent_group)
            
            # Import from file button
            import_btn = QPushButton("Import from File...")
            import_btn.clicked.connect(self.import_from_file)
            recent_layout.addWidget(import_btn)
            
            # Create new profile button
            new_btn = QPushButton("Create New Profile")
            new_btn.clicked.connect(self.create_new_profile)
            recent_layout.addWidget(new_btn)
            
            layout.addWidget(recent_group)
        
        layout.addStretch()
        parent.addWidget(widget)
    
    def create_action_panel(self, layout):
        """Create action buttons panel"""
        button_layout = QHBoxLayout()
        
        # Status label
        self.status_label = QLabel("")
        self.status_label.setStyleSheet("color: #6c757d; font-size: 11px;")
        button_layout.addWidget(self.status_label)
        
        button_layout.addStretch()
        
        # Cancel button
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_btn)
        
        # Main action button
        if self.mode == "open":
            self.action_btn = QPushButton("Open")
            self.action_btn.setEnabled(False)
        else:
            self.action_btn = QPushButton("Save")
            
        self.action_btn.setDefault(True)
        self.action_btn.clicked.connect(self.accept_action)
        button_layout.addWidget(self.action_btn)
        
        layout.addLayout(button_layout)
    
    def load_profiles(self):
        """Load available profiles"""
        try:
            self.profile_list.clear()
            
            profiles = self.profile_manager.list_profiles()
            
            if not profiles:
                # Show empty state
                item = QListWidgetItem("No profiles found")
                item.setFlags(item.flags() & ~Qt.ItemIsSelectable)
                item.setData(Qt.UserRole, None)
                self.profile_list.addItem(item)
                self.status_label.setText("No profiles available")
                return
            
            # Sort profiles by modification date (newest first)
            profiles.sort(key=lambda p: p.modified_at or datetime.min, reverse=True)
            
            for profile_meta in profiles:
                item = QListWidgetItem()
                item_widget = ProfileListItem(profile_meta)
                item.setSizeHint(item_widget.sizeHint())
                item.setData(Qt.UserRole, profile_meta)
                
                self.profile_list.addItem(item)
                self.profile_list.setItemWidget(item, item_widget)
            
            self.status_label.setText(f"{len(profiles)} profile(s) found")
            
        except Exception as e:
            logger.error(f"Failed to load profiles: {e}")
            QMessageBox.critical(self, "Error", f"Failed to load profiles:\n{str(e)}")
    
    def on_profile_selected(self):
        """Handle profile selection"""
        current_item = self.profile_list.currentItem()
        
        if not current_item or not current_item.data(Qt.UserRole):
            if self.mode == "open":
                self.action_btn.setEnabled(False)
                self.delete_btn.setEnabled(False)
                self.details_label.setText("Select a profile to view details")
            return
        
        metadata = current_item.data(Qt.UserRole)
        self.selected_profile_path = metadata.file_path
        
        if self.mode == "open":
            self.action_btn.setEnabled(True)
            self.delete_btn.setEnabled(True)
            self.update_profile_details(metadata)
        else:
            # Save mode - populate fields with existing data
            self.name_edit.setText(metadata.name)
            self.description_edit.setPlainText(metadata.description)
    
    def on_profile_double_clicked(self, item):
        """Handle profile double-click"""
        if self.mode == "open" and item.data(Qt.UserRole):
            self.accept_action()
    
    def update_profile_details(self, metadata: ProfileMetadata):
        """Update profile details display"""
        details = []
        
        details.append(f"<h3>{metadata.name}</h3>")
        
        if metadata.description:
            details.append(f"<p><b>Description:</b><br>{metadata.description}</p>")
        
        details.append(f"<p><b>Template:</b> {metadata.template_name.title()}</p>")
        
        if metadata.created_at:
            created_str = metadata.created_at.strftime("%B %d, %Y at %H:%M")
            details.append(f"<p><b>Created:</b> {created_str}</p>")
        
        if metadata.modified_at:
            modified_str = metadata.modified_at.strftime("%B %d, %Y at %H:%M")
            details.append(f"<p><b>Last Modified:</b> {modified_str}</p>")
        
        if metadata.file_size > 0:
            size_kb = metadata.file_size / 1024
            details.append(f"<p><b>File Size:</b> {size_kb:.1f} KB</p>")
        
        # Tags (if any)
        if metadata.tags:
            tags_str = ", ".join(metadata.tags)
            details.append(f"<p><b>Tags:</b> {tags_str}</p>")
        
        details.append(f"<p><b>File Path:</b><br><code>{metadata.file_path}</code></p>")
        
        self.details_label.setText("".join(details))
    
    def delete_profile(self):
        """Delete selected profile"""
        if not self.selected_profile_path:
            return
        
        current_item = self.profile_list.currentItem()
        if not current_item:
            return
        
        metadata = current_item.data(Qt.UserRole)
        
        reply = QMessageBox.warning(
            self,
            "Delete Profile",
            f"Are you sure you want to delete the profile '{metadata.name}'?\n\n"
            f"This action cannot be undone.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                self.profile_manager.delete_profile(self.selected_profile_path)
                self.load_profiles()  # Refresh list
                QMessageBox.information(self, "Success", "Profile deleted successfully.")
            except Exception as e:
                logger.error(f"Failed to delete profile: {e}")
                QMessageBox.critical(self, "Error", f"Failed to delete profile:\n{str(e)}")
    
    def import_from_file(self):
        """Import profile from file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Import CV Profile",
            "",
            "CV Profile Files (*.json);;All Files (*)"
        )
        
        if file_path:
            try:
                # Copy file to profiles directory
                imported_path = self.profile_manager.import_profile(file_path)
                self.selected_profile_path = imported_path
                self.load_profiles()  # Refresh list
                QMessageBox.information(self, "Success", "Profile imported successfully.")
            except Exception as e:
                logger.error(f"Failed to import profile: {e}")
                QMessageBox.critical(self, "Error", f"Failed to import profile:\n{str(e)}")
    
    def create_new_profile(self):
        """Create new profile"""
        self.selected_profile_path = None
        self.accept()
    
    def accept_action(self):
        """Accept the dialog action"""
        if self.mode == "save":
            # Validate save inputs
            name = self.name_edit.text().strip()
            if not name:
                QMessageBox.warning(self, "Invalid Input", "Please enter a profile name.")
                self.name_edit.setFocus()
                return
            
            # Generate file path
            safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_name = safe_name.replace(' ', '_')
            
            profiles_dir = Path("data/profiles")
            profiles_dir.mkdir(parents=True, exist_ok=True)
            
            profile_path = profiles_dir / f"{safe_name}.json"
            
            # Check if file exists
            if profile_path.exists():
                reply = QMessageBox.question(
                    self,
                    "File Exists",
                    f"A profile with the name '{name}' already exists.\n\n"
                    f"Do you want to overwrite it?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No
                )
                
                if reply == QMessageBox.No:
                    return
            
            self.selected_profile_path = str(profile_path)
        
        elif self.mode == "open":
            if not self.selected_profile_path:
                QMessageBox.warning(self, "No Selection", "Please select a profile to open.")
                return
        
        self.accept()
    
    def get_profile_name(self) -> str:
        """Get profile name for save mode"""
        if self.mode == "save":
            return self.name_edit.text().strip()
        return ""
    
    def get_profile_description(self) -> str:
        """Get profile description for save mode"""
        if self.mode == "save":
            return self.description_edit.toPlainText().strip()
        return ""
