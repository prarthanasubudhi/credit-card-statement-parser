Got it! I’ve updated the README to **mention the scarcity of real PDFs online** and clarify that **currently only Axis Bank is implemented**, but the structure supports adding the other banks. Here’s the revised version ready to paste:

---

```markdown
# Axis Bank Statement Parser with JSON and CSV Output Files

**One-line description:**  
A Python-based PDF parser that extracts key fields and transactions from credit card statements, and saves them as CSV and JSON files.  

> **Current Status:** Only Axis Bank parser implemented due to scarcity of real sample statements online. Structured to add 4 more banks (Kotak, HDFC, ICICI, SBI) once sample PDFs are available.

---

## Project Structure

```

Credit_statement_parser/
│── main.py                 # Entry point for parsing PDFs
│── parsers/                # Per-bank parser modules
│   │── **init**.py
│   │── axis_parser.py
│   │── base_parser.py
│── utils/                  # Helper modules
│   │── **init**.py
│   │── transactions.py
│── sample_pdfs/            # Example PDF statements
│   │── axis_statement.pdf
│── output/                 # Auto-generated CSV / JSON files
│── requirements.txt
│── README.md

````

---

## Features

- Extracts **summary fields**:  
  - Bank name  
  - Card holder  
  - Card last 4 digits  
  - Billing cycle (start & end)  
  - Total amount due  
  - Payment due date  

- Extracts **transactions table** from PDF and saves as:
  - `output/axis_transactions.csv`
  - `output/axis_transactions.json`  

- CLI-based parser, supports password-protected PDFs.

---

## Installation

1. **Create a virtual environment (recommended)**

py -m venv .venv
.venv\Scripts\Activate.ps1


2. **Upgrade pip & install dependencies**

py -m pip install --upgrade pip
py -m pip install -r requirements.txt


3. **Ensure output folder exists**

mkdir output


---

## Usage

**Basic run:**

py main.py sample_pdfs/axis_statement.pdf


**Password-protected PDF:**

py main.py sample_pdfs/axis_statement.pdf mypassword123

**Output:**

Console prints **summary fields**.
Generates **CSV & JSON files** in `output/` folder.

---

## Example Output (Summary)

json
{
  "bank": "Axis Bank",
  "card_holder": "ASHOKA CENTRE FOR BUSINESS & COMPUTER STUDIES",
  "card_last4": "9635",
  "billing_cycle": {"start": "01-04-2023", "end": "30-04-2023"},
  "total_amount_due": "1653228.37",
  "payment_due_date": null
}

---

## Output Files

| File                     | Description                                                         |
| ------------------------ | ------------------------------------------------------------------- |
| `axis_transactions.csv`  | Tabular transactions with Date, Particulars, Debit, Credit, Balance |
| `axis_transactions.json` | JSON array of transaction objects                                   |

---

## Supported Banks (Planned)

* Axis Bank ✅ (Implemented)
* Kotak Mahindra Bank
* HDFC Bank
* ICICI Bank
* SBI

> **Note:** Real sample statements for these banks are difficult to find online, so only Axis Bank is implemented at present. The code structure allows adding other banks once PDFs are available.

---

## How It Works

1. `main.py` orchestrates parsing and saving outputs.
2. `parsers/base_parser.py` is the abstract base class.
3. `parsers/axis_parser.py` implements Axis-specific PDF parsing.
4. `utils/transactions.py` extracts transaction tables and saves CSV/JSON.

---

## How to Add a New Bank

1. Create `<bank>_parser.py` in `parsers/` folder, inheriting `BaseParser`.
2. Implement `extract_data(pdf_path)` for:

   * Cardholder
   * Last 4 digits
   * Billing cycle
   * Total amount due
   * Payment due date
3. Add regex / heuristics for transaction extraction.
4. Test with a sample PDF, save output CSV/JSON.

---

## Notes / Limitations

* Current implementation works only for **Axis Bank PDF layout**.
* PDFs from different issuers may need **custom regex**.
* Scanned PDFs require **OCR** for text extraction.
* Use only **sample or synthetic PDFs**, never real personal financial data.
* Real sample statements for most banks are **not freely available online**; this is why Axis Bank is the only implemented parser so far.

---

## Demo / How to Present

1. Run `main.py` on `sample_pdfs/axis_statement.pdf`.
2. Show **console summary output**.
3. Open CSV/JSON in Excel or VS Code.
4. Explain how additional banks can be added.

---

## Future Improvements

* Implement parsers for Kotak, HDFC, ICICI, SBI once sample PDFs are available.
* Add OCR fallback for scanned PDFs.
* Automatic bank detection using PDF header text.
* Web-based UI for uploading PDFs and downloading CSV/JSON.
* Categorize expenses automatically from transactions.

---

## Author

**Prarthana Subudhi**
Email: prarthana.subudhi70@nmims.in
GitHub: (repo link here)

---

