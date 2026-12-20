import fitz  # PyMuPDF
import pdfplumber
import os
import csv
import argparse

def extract_text(doc, output_path):
    """Extracts text from the PDF and saves it to a file."""
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"Text extracted and saved to {output_path}")

def extract_images(doc, output_dir):
    """Extracts images from the PDF and saves them."""
    image_count = 0
    # iterate over PDF pages
    for page_index in range(len(doc)):
        # get the page itself
        page = doc[page_index]
        image_list = page.get_images(full=True)
        # print the number of images found on this page
        if image_list:
            print(f"[+] Found {len(image_list)} images on page {page_index + 1}")
        
        for image_index, img in enumerate(image_list, start=1):
            # get the XREF of the image
            xref = img[0]
            # extract the image bytes
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            # get the image extension
            image_ext = base_image["ext"]
            # save the image
            image_filename = f"image_{page_index + 1}_{image_index}.{image_ext}"
            image_filepath = os.path.join(output_dir, image_filename)
            with open(image_filepath, "wb") as image_file:
                image_file.write(image_bytes)
            image_count += 1
            
    if image_count > 0:
        print(f"Total of {image_count} images extracted and saved to {output_dir}")
    else:
        print("No images found in the PDF.")

def extract_tables(pdf_path, output_dir):
    """Extracts tables from the PDF and saves them as CSV files."""
    table_count = 0
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            if tables:
                print(f"[+] Found {len(tables)} tables on page {i + 1}")
                for j, table in enumerate(tables):
                    table_count += 1
                    table_filename = f"table_{i + 1}_{j + 1}.csv"
                    table_filepath = os.path.join(output_dir, table_filename)
                    with open(table_filepath, "w", newline="", encoding="utf-8") as f:
                        writer = csv.writer(f)
                        writer.writerows(table)
    
    if table_count > 0:
        print(f"Total of {table_count} tables extracted and saved to {output_dir}")
    else:
        print("No tables found in the PDF.")

def main():
    """Main function to process the PDF."""
    parser = argparse.ArgumentParser(description="Extract text, images, and tables from a PDF.")
    parser.add_argument("pdf_path", help="Path to the PDF file.")
    parser.add_argument("--no-text", action="store_true", help="Do not extract text.")
    parser.add_argument("--no-images", action="store_true", help="Do not extract images.")
    parser.add_argument("--no-tables", action="store_true", help="Do not extract tables.")
    parser.add_argument("--text-file", default="paper_text.txt", help="Output file for text.")
    parser.add_argument("--image-dir", default="pdf_images", help="Output directory for images.")
    parser.add_argument("--table-dir", default="tables", help="Output directory for tables.")
    args = parser.parse_args()

    if not os.path.exists(args.pdf_path):
        print(f"Error: PDF file not found at {args.pdf_path}")
        return

    # Create output directories if they don't exist
    if not args.no_images:
        os.makedirs(args.image_dir, exist_ok=True)
    if not args.no_tables:
        os.makedirs(args.table_dir, exist_ok=True)

    # Open the PDF with PyMuPDF
    try:
        doc = fitz.open(args.pdf_path)
    except Exception as e:
        print(f"Error opening PDF with PyMuPDF: {e}")
        return

    if not args.no_text:
        print("--- Extracting Text ---")
        extract_text(doc, args.text_file)
    
    if not args.no_images:
        print("\n--- Extracting Images ---")
        extract_images(doc, args.image_dir)
    
    doc.close()

    if not args.no_tables:
        print("\n--- Extracting Tables ---")
        extract_tables(args.pdf_path, args.table_dir)
    
    print("\nPDF processing complete.")


if __name__ == "__main__":
    main() 