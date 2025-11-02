import pdfplumber
import pandas as pd

def extract_transactions(pdf_path, password=None):
    transactions = []

    with pdfplumber.open(pdf_path, password=password) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            lines = text.split("\n")
            capture = False

            for line in lines:
                # Start capturing after the header line
                if "Tran Date" in line and "Particulars" in line:
                    capture = True
                    continue

                if "CLOSING BALANCE" in line:
                    capture = False
                    continue

                if capture:
                    parts = line.split()
                    if len(parts) >= 5:
                        transactions.append({
                            "Date": parts[0],
                            "Particulars": " ".join(parts[1:-3]),
                            "Debit": parts[-3],
                            "Credit": parts[-2],
                            "Balance": parts[-1]
                        })

    df = pd.DataFrame(transactions)

    # Save to CSV and JSON
    df.to_csv("output/axis_transactions.csv", index=False)
    df.to_json("output/axis_transactions.json", orient="records", indent=2)

    return df
