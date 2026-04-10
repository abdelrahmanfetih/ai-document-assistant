from pathlib import Path
from typing import List, Dict
from pypdf import PdfReader
import docx

from app.core.logging import logger


def load_txt(file_path: str) -> List[Dict]:
    """Load TXT document."""

    logger.info(f"Loading TXT file: {file_path}")

    documents = []

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    documents.append({
        "text": text,
        "metadata": {
            "source": Path(file_path).name
        }
    })

    return documents


def load_pdf(file_path: str) -> List[Dict]:
    """Load PDF document page by page."""

    logger.info(f"Loading PDF file: {file_path}")

    documents = []
    reader = PdfReader(file_path)

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        documents.append({
            "text": text,
            "metadata": {
                "source": Path(file_path).name,
                "page": page_number + 1
            }
        })

    return documents


def load_docx(file_path: str) -> List[Dict]:
    """Load DOCX document."""

    logger.info(f"Loading DOCX file: {file_path}")

    documents = []
    doc = docx.Document(file_path)

    full_text = []

    for para in doc.paragraphs:
        full_text.append(para.text)

    text = "\n".join(full_text)

    documents.append({
        "text": text,
        "metadata": {
            "source": Path(file_path).name
        }
    })

    return documents


def load_document(file_path: str) -> List[Dict]:

    suffix = Path(file_path).suffix.lower()

    if suffix == ".txt":
        return load_txt(file_path)

    elif suffix == ".pdf":
        return load_pdf(file_path)

    elif suffix == ".docx":
        return load_docx(file_path)

    else:
        raise ValueError(f"Unsupported file type: {suffix}")