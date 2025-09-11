import PyPDF2
import os
from typing import Optional


class PDFExtractor:
    """Handles PDF text extraction"""

    @staticmethod
    def extract_text_from_pdf(pdf_path: str) -> Optional[str]:
        """
        Extract text from PDF file

        Args:
            pdf_path (str): Path to the PDF file

        Returns:
            Optional[str]: Extracted text or None if extraction fails
        """
        try:
            text = ""
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                # Extract text from all pages
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text() + "\n"

            return text.strip()

        except FileNotFoundError:
            print(f"Error: File '{pdf_path}' not found.")
            return None
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return None

    @staticmethod
    def get_pdf_info(pdf_path: str) -> dict:
        """
        Get basic information about the PDF

        Args:
            pdf_path (str): Path to the PDF file

        Returns:
            dict: PDF information
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                info = {
                    'num_pages': len(pdf_reader.pages),
                    'title': pdf_reader.metadata.title if pdf_reader.metadata else 'Unknown',
                    'author': pdf_reader.metadata.author if pdf_reader.metadata else 'Unknown',
                    'file_size': f"{os.path.getsize(pdf_path) / 1024:.2f} KB"
                }

            return info

        except Exception as e:
            print(f"Error getting PDF info: {e}")
            return {}