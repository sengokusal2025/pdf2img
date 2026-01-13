---
name: pdf2img
description: Convert PDF documents to image files (PNG format). Use this skill when users need to extract pages from a PDF as images, convert PDF to PNG, or create image versions of PDF pages. Each page becomes a separate PNG file.
---

# PDF to Image Converter

This skill converts PDF documents into individual PNG images, with each page saved as a separate image file.

## Usage

To convert a PDF to images, run the pdf2img.py script with the PDF file path:

```bash
python scripts/pdf2img.py <path_to_pdf>
```

## What It Does

1. Takes a PDF file as input
2. Creates an output directory named `{pdf_filename}_images`
3. Converts each page to a PNG image (72 DPI by default)
4. Saves images as `page_001.png`, `page_002.png`, etc.

## Requirements

- PyMuPDF (fitz) library must be installed: `pip install PyMuPDF`

## Example

```bash
# Convert document.pdf to images
python scripts/pdf2img.py document.pdf

# Output:
# - Creates directory: document_images/
# - Saves: page_001.png, page_002.png, page_003.png, etc.
```

## Resolution Options

The script uses 72 DPI by default. To increase resolution, modify the script to use a scaling matrix:

```python
# For 144 DPI (2x zoom)
matrix = fitz.Matrix(2, 2)
pix = page.get_pixmap(matrix=matrix)
```

## Error Handling

The script handles:
- File not found errors
- PDF opening errors
- Directory creation errors

All errors are reported with descriptive messages.
