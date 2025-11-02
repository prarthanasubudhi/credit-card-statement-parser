# parsers/base_parser.py
class BaseParser:
    """
    Base class for all bank PDF parsers.
    """
    def extract_data(self, pdf_path, password=None):
        raise NotImplementedError("Subclasses must implement this method")
