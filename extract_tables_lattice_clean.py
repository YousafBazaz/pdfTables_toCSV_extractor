"""
Clean and simple PDF table extractor using Camelot.
Extracts tables from all pages of a PDF and saves them as CSV files.
"""

import camelot
import pandas as pd
import os
import sys


def group_tables_by_page(tables):
    """Group extracted tables by their page number."""
    tables_by_page = {}
    for table in tables:
        page_num = table.page
        if page_num not in tables_by_page:
            tables_by_page[page_num] = []
        tables_by_page[page_num].append(table)
    print(f"  Page {page_num}: {len(tables_by_page[page_num])} table(s) found")
    return tables_by_page


def combine_tables(page_tables):
    """Combine multiple tables into a single dataframe with separators."""
    combined_df = page_tables[0].df
    for table in page_tables[1:]:
        separator = pd.DataFrame([[""] * len(combined_df.columns)])
        combined_df = pd.concat([combined_df, separator, table.df], ignore_index=True)
    return combined_df


def save_page_tables(tables_by_page, output_dir):
    """Save combined tables for each page as CSV files."""
    for page_num in sorted(tables_by_page.keys()):
        page_tables = tables_by_page[page_num]
        combined_df = combine_tables(page_tables)
        
        csv_filename = f"page_{page_num}_tables.csv"
        csv_path = os.path.join(output_dir, csv_filename)
        combined_df.to_csv(csv_path, index=False, header=False)
        print(f"  Saved page {page_num}: {csv_filename} ({len(page_tables)} table(s) combined)")


def extract_tables_to_csv(pdf_path, output_dir="output"):
    """
    Extract tables from a PDF file and save each page's tables as a CSV.
    
    Args:
        pdf_path: Path to the input PDF file
        output_dir: Directory where CSV files will be saved (default: "output")
    
    Returns:
        Number of tables extracted
    """
    if not os.path.isfile(pdf_path):
        print(f"Error: PDF file not found: {pdf_path}")
        return 0
    
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Extracting tables from: {pdf_path}")
    tables = camelot.read_pdf(pdf_path, pages="all", flavor="lattice")
    
    if tables.n == 0:
        print("No tables found in the PDF.")
        return 0
    
    print(f"Found {tables.n} table(s)")
    
    tables_by_page = group_tables_by_page(tables)
    save_page_tables(tables_by_page, output_dir)
    
    print(f"\nSuccessfully extracted tables from {len(tables_by_page)} page(s) to '{output_dir}' directory")
    return tables.n


def main():
    """Main function to run the script."""
    # Check command line arguments
    if len(sys.argv) < 2:
        print("Usage: python extract_tables_lattice_clean.py <pdf_file> [output_dir]")
        print("\nExample:")
        print("  python extract_tables_lattice_clean.py document.pdf")
        print("  python extract_tables_lattice_clean.py document.pdf my_output")
        sys.exit(1)
    
    # Get PDF path and optional output directory
    pdf_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "output"
    
    # Extract tables
    count = extract_tables_to_csv(pdf_path, output_dir)
    
    # Exit with appropriate code
    sys.exit(0 if count > 0 else 1)


if __name__ == "__main__":
    main()
