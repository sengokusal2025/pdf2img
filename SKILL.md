---
name: pdf2img
description: Convert PDF documents to image files (PNG format). Use this skill when users need to extract pages from a PDF as images, convert PDF to PNG, or create image versions of PDF pages. Each page becomes a separate PNG file.
---

# PDF to Image Converter

This skill converts PDF documents into individual PNG images, with each page saved as a separate image file.

## Usage

```bash
python scripts/pdf2img.py <path_to_pdf> [--resize WIDTH HEIGHT]
```

## What It Does

1. Takes a PDF file as input
2. Creates an output directory named `{pdf_filename}_images`
3. Converts each page to a PNG image (72 DPI by default)
4. Saves images as `page_001.png`, `page_002.png`, etc.
5. Optionally resizes each image to the specified dimensions

## Requirements

- PyMuPDF (fitz) library must be installed: `pip install PyMuPDF`
- Pillow is required only when `--resize` is used: `pip install Pillow`

## Examples

```bash
# Convert document.pdf to images
python scripts/pdf2img.py document.pdf

# Convert and resize each page to 1280x720
python scripts/pdf2img.py document.pdf --resize 1280 720

# Output:
# - Creates directory: document_images/
# - Saves: page_001.png, page_002.png, page_003.png, etc.
```

## Error Handling

The script handles:
- File not found errors
- PDF opening errors
- Directory creation errors
- Missing Pillow when `--resize` is specified

All errors are reported with descriptive messages.
