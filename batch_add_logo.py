#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
GIMP Python-Fu Plugin: Batch Add Logo to Images
Adds a resized logo to the bottom-right corner of all images in a folder.

Installation:
    Copy this file to your GIMP plug-ins folder:
    Windows: %APPDATA%\\GIMP\\2.10\\plug-ins\\
    Linux: ~/.config/GIMP/2.10/plug-ins/
    macOS: ~/Library/Application Support/GIMP/2.10/plug-ins/

Usage:
    In GIMP: Filters > Batch > Add Resized Logo to Images
"""

from gimpfu import *
import os

# =============================================================================
# USER CONFIGURATION - Edit these values before running
# =============================================================================

# Folder containing images to process
INPUT_FOLDER = r"C:\.......\photos"

# Folder where processed images will be saved
OUTPUT_FOLDER = r"C:\.....\photos_with_logo"

# Path to your logo file (PNG with transparency recommended)
LOGO_PATH = r"C:\path\to\your\logo.png"

# Distance from bottom-right corner in pixels (positive = inward)
PADDING = 50

# Target width for the logo in pixels (height scales proportionally)
LOGO_TARGET_WIDTH = 1400

# =============================================================================
# PLUGIN CODE - Do not edit below
# =============================================================================

def batch_add_logo():
    """Main function to batch process images and add logo."""
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    supported_formats = (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif")
    processed_count = 0

    for filename in os.listdir(INPUT_FOLDER):
        # Skip hidden files and system files
        if filename.startswith('.'):
            continue
        if not filename.lower().endswith(supported_formats):
            continue

        img_path = os.path.join(INPUT_FOLDER, filename)

        # Skip if not a regular file
        if not os.path.isfile(img_path):
            continue
        image = pdb.gimp_file_load(img_path, img_path)
        drawable = pdb.gimp_image_get_active_layer(image)

        # Load and scale the logo
        logo_image = pdb.gimp_file_load(LOGO_PATH, LOGO_PATH)
        logo_layer = pdb.gimp_image_get_active_layer(logo_image)
        scale_ratio = float(LOGO_TARGET_WIDTH) / logo_layer.width
        new_width = int(logo_layer.width * scale_ratio)
        new_height = int(logo_layer.height * scale_ratio)
        pdb.gimp_image_scale(logo_image, new_width, new_height)
        scaled_logo_layer = pdb.gimp_image_get_active_layer(logo_image)

        # Copy logo to image
        pdb.gimp_edit_copy(scaled_logo_layer)
        floating_sel = pdb.gimp_edit_paste(drawable, True)

        # Position logo at bottom-right with padding
        x = image.width - new_width - PADDING
        y = image.height - new_height - PADDING
        pdb.gimp_layer_set_offsets(floating_sel, x, y)
        pdb.gimp_floating_sel_anchor(floating_sel)

        # Flatten image to merge layers
        drawable = pdb.gimp_image_flatten(image)

        # Export with original format preservation
        output_path = os.path.join(OUTPUT_FOLDER, filename)
        file_ext = os.path.splitext(filename)[1].lower()

        if file_ext == ".png":
            pdb.file_png_save(image, drawable, output_path, output_path, 0, 9, 1, 1, 1, 1, 1)
        elif file_ext in (".jpg", ".jpeg"):
            pdb.file_jpeg_save(image, drawable, output_path, output_path, 0.92, 0, 1, 1, "", 0, 1, 0, 0)
        elif file_ext in (".tiff", ".tif"):
            pdb.file_tiff_save(image, drawable, output_path, output_path, 0)
        elif file_ext == ".bmp":
            pdb.file_bmp_save(image, drawable, output_path, output_path)
        else:
            # Fallback to PNG for unsupported formats
            output_path = os.path.splitext(output_path)[0] + ".png"
            pdb.file_png_save(image, drawable, output_path, output_path, 0, 9, 1, 1, 1, 1, 1)

        # Cleanup
        pdb.gimp_image_delete(image)
        pdb.gimp_image_delete(logo_image)
        processed_count += 1

    pdb.gimp_message("Batch logo complete! Processed %d images." % processed_count)

register(
    "python_fu_batch_add_logo_resized",
    "Batch add resized logo to images",
    "Adds a resized logo to the bottom-right corner of images in a folder. "
    "Configure the paths and settings at the top of the script before running.",
    "Author", "Author", "2026",
    "Add Resized Logo to Images...",
    "",
    [],
    [],
    batch_add_logo,
    menu="<Toolbox>/Filters/Batch"
)

main()
