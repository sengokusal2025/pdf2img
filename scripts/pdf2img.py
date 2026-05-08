import sys
import os
import argparse
import fitz  # PyMuPDF

def pdf_to_images(pdf_path, resize=None):
    if not os.path.exists(pdf_path):
        print(f"Error: File '{pdf_path}' not found.")
        return

    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening PDF: {e}")
        return

    if resize is not None:
        try:
            from PIL import Image
        except ImportError:
            print("Error: Pillow is required for resizing. Install it with: pip install Pillow")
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
        pix = page.get_pixmap()
        output_file = os.path.join(output_dir, f"page_{i+1:03d}.png")
        pix.save(output_file)

        if resize is not None:
            img = Image.open(output_file)
            img_resized = img.resize(resize, Image.LANCZOS)
            img_resized.save(output_file)
            print(f"Saved {output_file} (resized to {resize[0]}x{resize[1]})")
        else:
            print(f"Saved {output_file}")

    print("Done.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert PDF pages to PNG images.")
    parser.add_argument("pdf_path", help="Path to the input PDF file")
    parser.add_argument(
        "--resize",
        nargs=2,
        type=int,
        metavar=("WIDTH", "HEIGHT"),
        help="Resize output images to WIDTH HEIGHT (e.g. --resize 1280 720)",
    )
    args = parser.parse_args()

    resize = tuple(args.resize) if args.resize else None
    pdf_to_images(args.pdf_path, resize=resize)
