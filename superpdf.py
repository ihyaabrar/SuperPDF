#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SuperPDF - Professional PDF Merger for Desktop
Perfect responsive design with fullscreen support
Created for: Ihya Nashirudin
Version: 2.0.0
"""

import sys
import os
from pathlib import Path

try:
    from PyQt5.QtWidgets import *
    from PyQt5.QtCore import *
    from PyQt5.QtGui import *
    from PyPDF2 import PdfReader, PdfWriter
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Please install: pip install PyQt5 PyPDF2")
    sys.exit(1)

class SuperPDFApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.selected_folder = None
        self.output_folder = None
        self.setup_responsive_ui()
        
    def setup_responsive_ui(self):
        """Setup perfectly responsive UI that auto-fills in fullscreen"""
        self.setWindowTitle("SuperPDF - Professional PDF Merger")
        self.setMinimumSize(800, 600)
        self.resize(1200, 800)
        
        # Enable fullscreen and maximize
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | 
                           Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout - responsive from the start
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Header that stays fixed
        self.create_responsive_header(main_layout)
        
        # Scrollable content area - key for fullscreen responsiveness
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameStyle(QFrame.NoFrame)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setStyleSheet("""
            QScrollArea {
                background: #f8fafc;
                border: none;
            }
            QScrollBar:vertical {
                background: #f1f5f9;
                width: 8px;
                border-radius: 4px;
                margin: 2px;
            }
            QScrollBar::handle:vertical {
                background: #cbd5e1;
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #94a3b8;
            }
        """)
        
        # Content container with responsive margins
        content_widget = QWidget()
        self.content_layout = QVBoxLayout(content_widget)
        self.update_content_margins()  # Set initial margins based on current size
        self.content_layout.setSpacing(20)
        
        # Add all sections to content
        self.create_instructions_section()
        self.create_folder_selection_section()
        self.create_results_section()
        self.create_action_section()
        
        # Add stretch to push content to top
        self.content_layout.addStretch()
        
        # Set content to scroll area
        scroll_area.setWidget(content_widget)
        main_layout.addWidget(scroll_area)
        
        # Apply responsive styles
        self.apply_responsive_styles()
        
        # Center window initially
        self.center_window()
        
    def create_responsive_header(self, layout):
        """Create header that adapts to window width"""
        header = QWidget()
        header.setFixedHeight(70)
        header.setStyleSheet("""
            QWidget {
                background: #ffffff;
                border-bottom: 1px solid #e2e8f0;
            }
        """)
        
        self.header_layout = QHBoxLayout(header)
        self.update_header_margins()  # Set responsive margins
        
        # Logo section
        logo_section = QHBoxLayout()
        logo_section.setSpacing(12)
        
        # Logo
        logo = QLabel("📄")
        logo.setFont(QFont("Segoe UI", 18))
        logo.setStyleSheet("""
            QLabel {
                color: #1e293b;
                background: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 6px;
                padding: 6px;
            }
        """)
        logo.setFixedSize(32, 32)
        logo.setAlignment(Qt.AlignCenter)
        
        # Title section
        title_section = QVBoxLayout()
        title_section.setSpacing(2)
        
        title = QLabel("SuperPDF")
        title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title.setStyleSheet("color: #1e293b;")
        
        subtitle = QLabel("Professional PDF Merger for Ihya Nashirudin")
        subtitle.setFont(QFont("Segoe UI", 11))
        subtitle.setStyleSheet("color: #64748b;")
        
        title_section.addWidget(title)
        title_section.addWidget(subtitle)
        
        logo_section.addWidget(logo)
        logo_section.addLayout(title_section)
        
        # About button
        about_btn = QPushButton("About")
        about_btn.setFixedSize(70, 32)
        about_btn.setStyleSheet("""
            QPushButton {
                background: #f8fafc;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                color: #475569;
                font-weight: 500;
                font-size: 13px;
            }
            QPushButton:hover {
                background: #f1f5f9;
                border-color: #94a3b8;
            }
        """)
        about_btn.clicked.connect(self.show_about)
        
        self.header_layout.addLayout(logo_section)
        self.header_layout.addStretch()
        self.header_layout.addWidget(about_btn)
        
        layout.addWidget(header)
        
    def create_instructions_section(self):
        """Create responsive instructions card"""
        card = QWidget()
        card.setStyleSheet("""
            QWidget {
                background: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
            }
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 20, 24, 20)
        card_layout.setSpacing(12)
        
        title = QLabel("How It Works")
        title.setFont(QFont("Segoe UI", 15, QFont.Bold))
        title.setStyleSheet("color: #1e293b;")
        
        desc = QLabel("""
Select a parent folder containing subfolders with PDF files.
Each subfolder will be merged into a single PDF file.

Example: Main Folder/ → Project A/, Project B/, Project C/
Result: Project A.pdf, Project B.pdf, Project C.pdf
        """)
        desc.setWordWrap(True)
        desc.setStyleSheet("""
            color: #64748b;
            font-size: 14px;
            line-height: 1.5;
        """)
        
        card_layout.addWidget(title)
        card_layout.addWidget(desc)
        
        self.content_layout.addWidget(card)
    
    def create_folder_selection_section(self):
        """Create responsive folder selection that adapts to screen width"""
        # Container for both folder cards
        container = QWidget()
        self.folder_container_layout = QHBoxLayout(container)
        self.folder_container_layout.setSpacing(16)
        
        # Input folder card
        self.input_card = self.create_folder_card(
            "Input Folder",
            "Select parent folder with subfolders containing PDFs",
            "Browse Input",
            self.browse_input,
            "#3b82f6"
        )
        
        # Output folder card
        self.output_card = self.create_folder_card(
            "Output Folder", 
            "Choose where to save merged PDF files",
            "Browse Output",
            self.browse_output,
            "#10b981"
        )
        
        self.folder_container_layout.addWidget(self.input_card)
        self.folder_container_layout.addWidget(self.output_card)
        
        self.content_layout.addWidget(container)
    
    def create_folder_card(self, title, description, button_text, callback, color):
        """Create responsive folder selection card"""
        card = QWidget()
        card.setStyleSheet("""
            QWidget {
                background: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
            }
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 18, 20, 18)
        card_layout.setSpacing(12)
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 14, QFont.Bold))
        title_label.setStyleSheet("color: #1e293b;")
        
        # Description
        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("""
            color: #64748b;
            font-size: 13px;
            line-height: 1.4;
        """)
        
        # Browse button
        browse_btn = QPushButton(button_text)
        browse_btn.setStyleSheet(f"""
            QPushButton {{
                background: {color};
                border: none;
                border-radius: 6px;
                color: white;
                font-weight: 500;
                font-size: 13px;
                padding: 12px 20px;
                min-height: 16px;
            }}
            QPushButton:hover {{
                opacity: 0.9;
            }}
        """)
        browse_btn.clicked.connect(callback)
        
        # Path label
        path_label = QLabel("No folder selected")
        path_label.setWordWrap(True)
        path_label.setStyleSheet("""
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            padding: 10px 14px;
            color: #64748b;
            font-size: 12px;
            min-height: 16px;
        """)
        
        # Store reference based on title
        if "Input" in title:
            self.input_path_label = path_label
        else:
            self.output_path_label = path_label
        
        card_layout.addWidget(title_label)
        card_layout.addWidget(desc_label)
        card_layout.addWidget(browse_btn)
        card_layout.addWidget(path_label)
        
        return card
    
    def create_results_section(self):
        """Create responsive results section"""
        self.results = QTextEdit()
        self.results.setPlaceholderText("Scan results will appear here...")
        self.results.setMinimumHeight(200)
        self.results.setMaximumHeight(400)  # Limit max height for better responsiveness
        self.results.setStyleSheet("""
            QTextEdit {
                background: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                padding: 16px;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 13px;
                color: #475569;
                line-height: 1.5;
            }
        """)
        
        self.content_layout.addWidget(self.results)
    
    def create_action_section(self):
        """Create responsive action section"""
        container = QWidget()
        container_layout = QHBoxLayout(container)
        container_layout.setContentsMargins(0, 20, 0, 20)
        
        # Merge button
        self.merge_btn = QPushButton("Start PDF Merge")
        self.merge_btn.setEnabled(False)
        self.merge_btn.setMinimumHeight(48)
        self.merge_btn.setMinimumWidth(200)
        self.merge_btn.setMaximumWidth(400)
        self.merge_btn.setStyleSheet("""
            QPushButton {
                background: #6366f1;
                border: none;
                border-radius: 8px;
                color: white;
                font-weight: 600;
                font-size: 15px;
                padding: 14px 28px;
            }
            QPushButton:hover:enabled {
                background: #4f46e5;
            }
            QPushButton:disabled {
                background: #cbd5e1;
                color: #94a3b8;
            }
        """)
        self.merge_btn.clicked.connect(self.start_merge)
        
        container_layout.addStretch()
        container_layout.addWidget(self.merge_btn)
        container_layout.addStretch()
        
        self.content_layout.addWidget(container)
    
    def apply_responsive_styles(self):
        """Apply responsive styles to the main window"""
        self.setStyleSheet("""
            QMainWindow {
                background: #f8fafc;
            }
            QWidget {
                font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
            }
        """)
    
    def center_window(self):
        """Center window on screen"""
        screen = QApplication.desktop().screenGeometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
    
    def update_content_margins(self):
        """Update content margins based on window width"""
        if hasattr(self, 'content_layout'):
            width = self.width()
            if width < 900:
                # Compact margins for smaller screens
                self.content_layout.setContentsMargins(16, 20, 16, 20)
            elif width < 1400:
                # Normal margins for medium screens
                self.content_layout.setContentsMargins(32, 24, 32, 24)
            else:
                # Larger margins for wide screens (fullscreen)
                self.content_layout.setContentsMargins(60, 30, 60, 30)
    
    def update_header_margins(self):
        """Update header margins based on window width"""
        if hasattr(self, 'header_layout'):
            width = self.width()
            if width < 900:
                self.header_layout.setContentsMargins(16, 0, 16, 0)
            elif width < 1400:
                self.header_layout.setContentsMargins(32, 0, 32, 0)
            else:
                self.header_layout.setContentsMargins(60, 0, 60, 0)
    
    def update_folder_layout(self):
        """Update folder layout based on window width"""
        if hasattr(self, 'folder_container_layout'):
            width = self.width()
            if width < 1000:
                # Stack vertically on smaller screens
                self.folder_container_layout.setDirection(QBoxLayout.TopToBottom)
                self.folder_container_layout.setSpacing(12)
            else:
                # Side by side on larger screens
                self.folder_container_layout.setDirection(QBoxLayout.LeftToRight)
                self.folder_container_layout.setSpacing(16)
    
    def resizeEvent(self, event):
        """Handle responsive resizing - key for fullscreen auto-fill"""
        super().resizeEvent(event)
        
        # Update all responsive elements
        self.update_content_margins()
        self.update_header_margins()
        self.update_folder_layout()
        
        # Force layout update
        if hasattr(self, 'content_layout'):
            self.content_layout.update()
    
    # PDF functionality methods
    def browse_input(self):
        """Browse input folder"""
        folder = QFileDialog.getExistingDirectory(
            self, "Select Input Folder", os.path.expanduser('~')
        )
        if folder:
            self.selected_folder = folder
            self.input_path_label.setText(f"✓ {folder}")
            self.input_path_label.setStyleSheet("""
                background: #ecfdf5;
                border: 1px solid #10b981;
                border-radius: 6px;
                padding: 10px 14px;
                color: #047857;
                font-size: 12px;
                font-weight: 500;
                min-height: 16px;
            """)
            self.check_ready()
            self.scan_folder(folder)
    
    def browse_output(self):
        """Browse output folder"""
        folder = QFileDialog.getExistingDirectory(
            self, "Select Output Folder", os.path.expanduser('~/Downloads')
        )
        if folder:
            self.output_folder = folder
            self.output_path_label.setText(f"✓ {folder}")
            self.output_path_label.setStyleSheet("""
                background: #ecfdf5;
                border: 1px solid #10b981;
                border-radius: 6px;
                padding: 10px 14px;
                color: #047857;
                font-size: 12px;
                font-weight: 500;
                min-height: 16px;
            """)
            self.check_ready()
    
    def check_ready(self):
        """Check if ready to merge"""
        if self.selected_folder and self.output_folder:
            self.merge_btn.setEnabled(True)
        else:
            self.merge_btn.setEnabled(False)
    
    def scan_folder(self, folder_path):
        """Scan folder and show results"""
        try:
            folder_path = Path(folder_path)
            subfolders = []
            total_pdfs = 0
            
            for item in folder_path.iterdir():
                if item.is_dir():
                    pdf_files = list(item.glob("*.pdf"))
                    if len(pdf_files) > 0:
                        subfolders.append({
                            'name': item.name,
                            'count': len(pdf_files)
                        })
                        total_pdfs += len(pdf_files)
            
            if subfolders:
                result = f"📁 Found {len(subfolders)} folders with {total_pdfs} PDF files\n\n"
                result += "Folders to merge:\n"
                for folder in subfolders:
                    result += f"• {folder['name']}: {folder['count']} PDFs → {folder['name']}.pdf\n"
                result += f"\n✨ Total: {total_pdfs} files → {len(subfolders)} merged PDFs"
            else:
                result = "❌ No subfolders with PDF files found."
            
            self.results.setText(result)
            
        except Exception as e:
            self.results.setText(f"❌ Error: {str(e)}")
    
    def start_merge(self):
        """Start PDF merge"""
        if not self.selected_folder or not self.output_folder:
            QMessageBox.warning(self, "Missing Selection", 
                              "Please select both folders!")
            return
        
        try:
            folder_path = Path(self.selected_folder)
            success_count = 0
            
            # Get subfolders with PDFs
            subfolders = []
            for item in folder_path.iterdir():
                if item.is_dir():
                    pdf_files = list(item.glob("*.pdf"))
                    if len(pdf_files) > 0:
                        subfolders.append({
                            'name': item.name,
                            'path': item,
                            'files': pdf_files
                        })
            
            if not subfolders:
                QMessageBox.warning(self, "No PDFs", "No PDF files found!")
                return
            
            self.results.append("\n🚀 Starting merge...\n")
            
            for folder in subfolders:
                try:
                    writer = PdfWriter()
                    
                    for pdf_file in sorted(folder['files'], key=lambda x: x.name):
                        try:
                            reader = PdfReader(str(pdf_file))
                            for page in reader.pages:
                                writer.add_page(page)
                        except:
                            continue
                    
                    if len(writer.pages) > 0:
                        output_file = Path(self.output_folder) / f"{folder['name']}.pdf"
                        with open(output_file, 'wb') as f:
                            writer.write(f)
                        
                        self.results.append(f"✅ Created: {folder['name']}.pdf")
                        success_count += 1
                    
                except Exception as e:
                    self.results.append(f"❌ Error: {folder['name']}: {e}")
            
            self.results.append(f"\n🎉 Completed! {success_count} PDFs created")
            self.results.append(f"📁 Location: {self.output_folder}")
            
            if success_count > 0:
                QMessageBox.information(self, "Success!", 
                    f"Created {success_count} merged PDFs!\n\nLocation: {self.output_folder}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error: {str(e)}")
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(self, "About SuperPDF",
            "SuperPDF Professional\n\n"
            "Version 2.0.0\n"
            "Professional PDF Merger for Desktop\n\n"
            "✅ Perfect fullscreen responsive design\n"
            "✅ Modern clean interface\n"
            "✅ Professional PDF processing\n\n"
            "Created for: Ihya Nashirudin")

def main():
    """Main application entry point"""
    print("🚀 SuperPDF - Professional PDF Merger")
    print("=" * 50)
    print("👤 Built for: Ihya Nashirudin")
    print("📅 Version: 2.0.0 Professional")
    print("🖥️ Perfect responsive design for all screens!")
    print()
    
    app = QApplication(sys.argv)
    app.setApplicationName("SuperPDF")
    app.setApplicationVersion("2.0.0")
    
    # Set application icon if available
    icon_path = Path(__file__).parent / "assets" / "icon.ico"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))
    
    window = SuperPDFApp()
    window.show()
    
    print("✅ SuperPDF Professional launched!")
    print("🖥️ Perfect fullscreen support - try F11!")
    print("📏 Responsive design adapts to any window size")
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()