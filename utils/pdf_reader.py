# utils/pdf_reader.py (improved)
import pdfplumber
from PyPDF2 import PdfReader

class PDFReader:
    @staticmethod
    def read_pdf(pdf_path, password=None):
        try:
            reader = PdfReader(pdf_path)
            if reader.is_encrypted:
                # try with provided password first
                if password:
                    try:
                        reader.decrypt(password)
                    except Exception:
                        # will raise below
                        pass

                # if still encrypted, ask for password interactively
                if reader.is_encrypted:
                    raise Exception("PDF is encrypted. Provide a correct password.")

            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                text += page_text or ""
            # If text is empty (scanned image), you can later add OCR fallback
            return text

        except Exception as e:
            print(f"[PDFReader] Error reading PDF: {e}")
            return None
