"""
Document Loading Utilities
"""

import os
from pathlib import Path
from typing import List, Optional


class DocumentLoader:
    """
    Utility for loading various document types.

    Supports PDF, DOCX, and TXT files.
    """

    SUPPORTED_EXTENSIONS = [".pdf", ".docx", ".txt", ".md"]

    def __init__(self):
        pass

    def load(self, file_path: str) -> Optional[str]:
        """
        Load a document from file path.

        Args:
            file_path: Path to the document

        Returns:
            Document content as string, or None if failed
        """
        path = Path(file_path)

        if not path.exists():
            print(f"File not found: {file_path}")
            return None

        extension = path.suffix.lower()

        if extension == ".pdf":
            return self._load_pdf(path)
        elif extension == ".docx":
            return self._load_docx(path)
        elif extension in [".txt", ".md"]:
            return self._load_text(path)
        else:
            print(f"Unsupported file type: {extension}")
            return None

    def _load_pdf(self, path: Path) -> Optional[str]:
        """Load PDF file"""
        try:
            from PyPDF2 import PdfReader

            reader = PdfReader(str(path))
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()

        except ImportError:
            print("PyPDF2 not installed. Cannot load PDF files.")
            return None
        except Exception as e:
            print(f"Error loading PDF: {e}")
            return None

    def _load_docx(self, path: Path) -> Optional[str]:
        """Load DOCX file"""
        try:
            from docx import Document

            doc = Document(str(path))
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()

        except ImportError:
            print("python-docx not installed. Cannot load DOCX files.")
            return None
        except Exception as e:
            print(f"Error loading DOCX: {e}")
            return None

    def _load_text(self, path: Path) -> Optional[str]:
        """Load text file"""
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except Exception as e:
            print(f"Error loading text file: {e}")
            return None

    def load_directory(self, directory_path: str) -> List[str]:
        """
        Load all supported documents from a directory.

        Args:
            directory_path: Path to directory

        Returns:
            List of document contents
        """
        path = Path(directory_path)

        if not path.exists() or not path.is_dir():
            print(f"Directory not found: {directory_path}")
            return []

        documents = []
        for ext in self.SUPPORTED_EXTENSIONS:
            for file_path in path.glob(f"*{ext}"):
                content = self.load(str(file_path))
                if content:
                    documents.append(content)

        return documents

    def load_from_upload(self, uploaded_file) -> Optional[str]:
        """
        Load a document from a Streamlit uploaded file.

        Args:
            uploaded_file: Streamlit UploadedFile object

        Returns:
            Document content as string
        """
        import tempfile

        # Save to temporary file
        suffix = Path(uploaded_file.name).suffix
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded_file.getvalue())
            tmp_path = tmp.name

        try:
            content = self.load(tmp_path)
            return content
        finally:
            os.unlink(tmp_path)
