# parsers/axis_parser.py
import re
from parsers.base_parser import BaseParser
from utils.pdf_reader import PDFReader

class AxisParser(BaseParser):
    """
    Parser for Axis Bank credit card statements.
    Extracts:
      - card_holder
      - card_last4
      - billing_cycle (start, end)
      - total_amount_due
      - payment_due_date
    """

    def extract_data(self, pdf_path, password=None):
        text = PDFReader.read_pdf(pdf_path, password)

        if not text:
            return None

        data = {
            "bank": "Axis Bank",
            "card_holder": self._extract_card_holder(text),
            "card_last4": self._extract_last4(text),
            "billing_cycle": self._extract_billing_cycle(text),
            "total_amount_due": self._extract_total_due(text),
            "payment_due_date": self._extract_due_date(text)
        }
        return data

    def _extract_card_holder(self, text):
    # Extract account holder name
        match = re.search(r"^(.*?)\n\s*Joint Holder", text)
        return match.group(1).strip() if match else None

    def _extract_last4(self, text):
        # Axis may mask like XXXX 1234 or XXXX-1234 or **** 1234
        match = re.search(r"(?:XXXX|\*{4})[\s\-]?(\d{4})", text)
        if match:
            return match.group(1)
        # fallback: search for 'Card Number' followed by last 4
        match = re.search(r"Card\s*Number[:\s]*.*?(\d{4})", text, re.IGNORECASE)
        return match.group(1) if match else None

    def _extract_billing_cycle(self, text):
        match = re.search(r"for the period\s*\(From\s*:\s*(\d{2}-\d{2}-\d{4})\s*To\s*:\s*(\d{2}-\d{2}-\d{4})\)", text)
        if match:
            return {"start": match.group(1), "end": match.group(2)}
        return None

    
    def _extract_total_due(self, text):
        match = re.search(r"CLOSING BALANCE\s+([\d,]+\.\d+)", text)
        return match.group(1) if match else None

    def _extract_due_date(self, text):
        # Examples: "Payment Due Date: 10 May 2024" or "Due Date 10-May-2024"
        match = re.search(r"(?:Payment\s*Due\s*Date|Due\s*Date)\s*[:\-]?\s*(\d{1,2}\s?\w+\s?\d{4}|\d{1,2}[-/]\w+[-/]\d{4})", text, re.IGNORECASE)
        return match.group(1) if match else None
