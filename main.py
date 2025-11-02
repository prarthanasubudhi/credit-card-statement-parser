# main.py
import sys
from parsers.axis_parser import AxisParser

from parsers.axis_parser import AxisParser
from utils.transactions import extract_transactions

pdf_file = "sample_pdfs/axis_statement.pdf"
parser = AxisParser()

# Summary
summary = parser.extract_data(pdf_file)
print("Summary:", summary)

# Transactions
df_transactions = extract_transactions(pdf_file)
print("Transactions saved:", df_transactions.shape[0], "rows")

def parse_pdf_with_parser(parser_cls, pdf_path, password=None):
    parser = parser_cls()
    return parser.extract_data(pdf_path, password)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path-to-pdf> [password]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    password = sys.argv[2] if len(sys.argv) > 2 else None

    result = parse_pdf_with_parser(AxisParser, pdf_path, password)
    print("Extracted:", result)


