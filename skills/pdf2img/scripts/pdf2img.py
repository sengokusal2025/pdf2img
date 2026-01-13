import sys
import os
import fitz  # PyMuPDF

def pdf_to_images(pdf_path):
    if not os.path.exists(pdf_path):
        print(f"Error: File '{pdf_path}' not found.")
        return

    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening PDF: {e}")
        return

    output_dir = os.path.splitext(os.path.basename(pdf_path))[0] + "_images"
    
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
            print(f"Created directory: {output_dir}")
        except OSError as e:
            print(f"Error creating directory: {e}")
            return

    print(f"Converting '{pdf_path}' to images...")
    
    for i, page in enumerate(doc):
        # Default is 72 dpi. To increase resolution, use matrix.
        # matrix = fitz.Matrix(2, 2) # Zoom 2x (144 dpi)
        # pix = page.get_pixmap(matrix=matrix)
        pix = page.get_pixmap()
        output_file = os.path.join(output_dir, f"page_{i+1:03d}.png")
        pix.save(output_file)
        print(f"Saved {output_file}")
        
    print("Done.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_images.py <path_to_pdf>")
    else:
        pdf_to_images(sys.argv[1])
