import os
from PyPDF2 import PdfMerger

def merge_pdfs(pdf_list, output_filename="merged_document.pdf"):
    """
    Merges a list of PDF files into a single output file.

    Args:
        pdf_list (list): A list of strings, where each string is the path 
                         to an input PDF file.
        output_filename (str): The name for the resulting merged PDF file.
    """
    if not pdf_list:
        print("Error: The list of PDF files is empty.")
        return

    # Create a PdfMerger object
    merger = PdfMerger()

    print(f"Starting merge operation...")
    
    # Iterate through the list of PDF files
    for pdf in pdf_list:
        if not os.path.exists(pdf):
            print(f"Warning: File not found: {pdf}. Skipping.")
            continue
        
        try:
            # Append the current PDF to the merger object
            merger.append(pdf)
            print(f"Successfully appended: {pdf}")
        except Exception as e:
            print(f"Error processing file {pdf}: {e}")
            
    # Write the merged PDF content to the output file
    try:
        with open(output_filename, "wb") as output_file:
            merger.write(output_file)
        print(f"\nSuccess! Merged PDF saved as: {output_filename}")
    except Exception as e:
        print(f"Error writing output file: {e}")
    finally:
        # Close the merger object
        merger.close()


if __name__ == "__main__":
    # --- IMPORTANT SETUP ---
    # 1. Install the necessary library: pip install pypdf2
    # 2. Place your PDF files (e.g., file1.pdf and file2.pdf) in the same
    #    directory as this script.
    
    # Define the input files and the desired output file name
    input_pdfs = [
        "document_part_1.pdf",
        "document_part_2.pdf",
        "optional_third_part.pdf" # If this file doesn't exist, the script will skip it
    ]
    
    output_name = "Quarterly_Report_Merged.pdf"

    merge_pdfs(input_pdfs, output_name)
