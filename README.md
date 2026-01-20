# Batch Add Logo - GIMP Plugin

A GIMP Python-Fu plugin that adds a resized logo to the bottom-right corner of all images in a folder.

## Features

- Batch process multiple images at once
- Automatically resize logo to specified width (maintains aspect ratio)
- Configurable padding from image edges
- Preserves original image format (PNG, JPG, JPEG, BMP, TIFF)
- Supports transparent PNG logos

## Requirements

- **GIMP 2.10.x** (uses Python-Fu / Python 2.7)

> **Note:** This plugin is designed for GIMP 2.10. GIMP 3.0 uses a different Python API and is not compatible.

## Installation

### Automatic (Windows)

1. Double-click `install.bat`
2. The script will be copied to your GIMP plug-ins folder
3. Restart GIMP

### Manual

Copy `batch_add_logo.py` to your GIMP plug-ins folder:

| OS      | Path                                              |
|---------|---------------------------------------------------|
| Windows | `%APPDATA%\GIMP\2.10\plug-ins\`                   |
| Linux   | `~/.config/GIMP/2.10/plug-ins/`                   |
| macOS   | `~/Library/Application Support/GIMP/2.10/plug-ins/` |

After copying, restart GIMP.

## Configuration

Before running the plugin, edit the configuration section at the top of `batch_add_logo.py`:

```python
# Folder containing images to process
INPUT_FOLDER = r"C:\....\photos"

# Folder where processed images will be saved
OUTPUT_FOLDER = r"C:\....\photos_with_logo"

# Path to your logo file (PNG with transparency recommended)
LOGO_PATH = r"C:\path\to\your\logo.png"

# Distance from bottom-right corner in pixels (positive = inward)
PADDING = 100

# Target width for the logo in pixels (height scales proportionally)
LOGO_TARGET_WIDTH = 1400
```

## Usage

1. Open GIMP
2. Go to **Filters → Batch → Add Resized Logo to Images...**
3. The plugin will process all images in your configured input folder
4. Processed images will be saved to your configured output folder
5. A message will appear when processing is complete

## Supported Formats

| Format | Input | Output |
|--------|-------|--------|
| PNG    | ✅    | ✅     |
| JPG/JPEG | ✅  | ✅     |
| BMP    | ✅    | ✅     |
| TIFF   | ✅    | ✅     |


