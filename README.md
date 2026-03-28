# SuperPDF - Professional PDF Merger

A modern, responsive desktop application for merging PDF files with perfect fullscreen support.

## Features

✅ **Professional PDF Merging** - Merge PDFs from subfolders into individual files  
✅ **Perfect Responsive Design** - Auto-fills beautifully in fullscreen mode  
✅ **Modern Clean Interface** - Professional UI with smooth animations  
✅ **Windows Installation** - Easy installer for Windows systems  
✅ **Cross-Platform Support** - Works on Windows, macOS, and Linux  

## Installation

### Windows Installer
1. Download `SuperPDF_Setup.exe` from releases
2. Run the installer as administrator
3. Follow the installation wizard
4. Launch SuperPDF from Start Menu or Desktop

### Manual Installation
```bash
# Clone or download the project
git clone <repository_url>
cd SuperPDF

# Install dependencies
pip install -r requirements.txt

# Run the application
python superpdf.py
```

## Usage

1. **Select Input Folder** - Choose folder containing subfolders with PDF files
2. **Select Output Folder** - Choose where to save merged PDFs
3. **Preview Results** - See what will be merged before processing
4. **Start Merge** - Click to begin PDF merging process

### Folder Structure Example
```
Main Folder/
├── Project A/          (contains PDFs) → Project A.pdf
├── Project B/          (contains PDFs) → Project B.pdf
└── Project C/          (contains PDFs) → Project C.pdf
```

## System Requirements

- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: 3.7+ (for manual installation)
- **Memory**: 4GB RAM minimum
- **Storage**: 100MB free space

## Features

### Responsive Design
- Perfect fullscreen support without layout issues
- Auto-adjusting margins and spacing
- Responsive folder card layouts
- Smooth scrolling on any screen size

### Professional Interface
- Modern clean design with Segoe UI fonts
- Subtle colors and professional styling
- Card-based layout for better organization
- Intuitive navigation and controls

### Advanced PDF Processing
- Handles encrypted PDFs automatically
- Maintains original page quality
- Progress tracking with detailed logs
- Error handling and recovery

## Technical Details

- **Framework**: PyQt5 for cross-platform GUI
- **PDF Engine**: PyPDF2 for reliable processing  
- **Build Tool**: PyInstaller for standalone executables
- **Architecture**: Responsive MVC pattern

## Version History

- **v2.0.0** - Professional responsive design with perfect fullscreen
- **v1.0.0** - Initial release with basic PDF merging

## Support

Created specifically for **Ihya Nashirudin** with professional desktop PDF management needs.

For technical support or feature requests, please refer to the application's About dialog.

## License

Professional desktop application - All rights reserved.