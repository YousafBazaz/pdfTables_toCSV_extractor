# PDF Tables to CSV Extractor

A clean and simple Python tool to extract tables from PDF files and save them as CSV files using Camelot.

## Features

- 🚀 **Simple to use** - Just provide a PDF file path
- 📄 **Automatic page processing** - Extracts tables from all pages
- 🔄 **Smart grouping** - Combines multiple tables from the same page into one CSV
- 📊 **Clean output** - One CSV file per page with proper formatting
- 🎯 **Lattice detection** - Uses Camelot's lattice method for PDFs with bordered tables

## Prerequisites

- Python 3.7 or higher
- Ghostscript (required by Camelot)

### Installing Ghostscript

**Windows:**

```bash
# Download and install from: https://ghostscript.com/releases/gsdnld.html
# Or use chocolatey:
choco install ghostscript
```

**macOS:**

```bash
brew install ghostscript
```

**Linux:**

```bash
sudo apt-get install ghostscript  # Debian/Ubuntu
sudo yum install ghostscript      # CentOS/RHEL
```

## Installation

1. Clone or download this repository

2. Create a virtual environment (recommended):

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Extract tables from a PDF file:

```bash
python extract_tables_lattice_clean.py your_document.pdf
```

This will:

- Extract all tables from all pages
- Combine tables from the same page
- Save results to the `output` folder as `page_1_tables.csv`, `page_2_tables.csv`, etc.

### Custom Output Directory

Specify a different output directory:

```bash
python extract_tables_lattice_clean.py your_document.pdf my_output_folder
```

## Example

```bash
# Extract tables from euconform.pdf
python extract_tables_lattice_clean.py euconform.pdf

# Output:
# Extracting tables from: euconform.pdf
# Found 4 table(s)
#   Saved page 1: page_1_tables.csv (3 table(s) combined)
#   Saved page 2: page_2_tables.csv (1 table(s) combined)
# Successfully extracted tables from 2 page(s) to 'output' directory
```

## How It Works

1. **PDF Processing**: Uses Camelot's lattice method to detect tables with clear borders
2. **Grouping**: Groups all tables found on the same page
3. **Combining**: Merges multiple tables from a page with blank row separators
4. **Export**: Saves each page's combined tables as a separate CSV file

## File Structure

```
pdfTables_toCSV_extractor/
├── extract_tables_lattice_clean.py  # Main extraction script
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
└── output/                           # Generated CSV files (created automatically)
```

## Output Format

- **File naming**: `page_X_tables.csv` where X is the page number
- **Format**: Standard CSV without headers
- **Separators**: Empty rows between tables from the same page
- **Encoding**: UTF-8

## Troubleshooting

### No tables found

- Ensure your PDF has tables with clear borders (lines/grids)
- For tables without borders, consider using `flavor="stream"` instead

### Import errors

- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Verify Ghostscript is installed and in your PATH

### Poor extraction quality

- The lattice method works best with bordered tables
- Check if the PDF is a scanned image (may need OCR preprocessing)

## Dependencies

- **camelot-py**: PDF table extraction library
- **pandas**: Data manipulation and CSV export
- **opencv-python**: Image processing (required by Camelot)
- **numpy**: Numerical operations
- **pdfminer.six**: PDF parsing

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues or pull requests for improvements!

## Acknowledgments

Built with [Camelot](https://camelot-py.readthedocs.io/), a powerful PDF table extraction library.
