from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone

from pypdf import PdfReader
from docx import Document


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}
MAX_FILE_SIZE_MB = 20


def calculate_file_hash(file_path: Path) -> str:
    """Calculate the SHA-256 hash of a document."""

    file_hash = sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            file_hash.update(chunk)

    return file_hash.hexdigest()


def extract_pdf(file_path: Path) -> tuple[str, int]:
    """Extract text from PDF while preserving page references."""

    reader = PdfReader(str(file_path))
    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""
        extracted_pages.append(
            f"[Page {page_number}]\n{page_text}"
        )

    return "\n\n".join(extracted_pages), len(reader.pages)


def extract_docx(file_path: Path) -> str:
    """Extract paragraphs and tables from a Word document."""

    document = Document(str(file_path))
    extracted_content = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_content.append(paragraph.text.strip())

    for table in document.tables:
        for row in table.rows:
            row_content = " | ".join(
                cell.text.strip() for cell in row.cells
            )
            extracted_content.append(row_content)

    return "\n".join(extracted_content)


def extract_txt(file_path: Path) -> str:
    """Read a UTF-8 text document."""

    return file_path.read_text(encoding="utf-8-sig")


def parse_document(file_path: str | Path) -> dict:
    """
    Validate and extract a document.

    Returns document metadata and extracted text.
    """

    file_path = Path(file_path)

    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type: {extension}. "
            f"Supported formats: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    file_size_bytes = file_path.stat().st_size
    max_size_bytes = MAX_FILE_SIZE_MB * 1024 * 1024

    if file_size_bytes > max_size_bytes:
        raise ValueError(
            f"File exceeds the maximum size of {MAX_FILE_SIZE_MB} MB."
        )

    if file_size_bytes == 0:
        raise ValueError("The uploaded file is empty.")

    page_count = None

    if extension == ".pdf":
        extracted_text, page_count = extract_pdf(file_path)

    elif extension == ".docx":
        extracted_text = extract_docx(file_path)

    else:
        extracted_text = extract_txt(file_path)

    if not extracted_text.strip():
        raise ValueError("No readable text was found in the document.")

    return {
        "file_name": file_path.name,
        "file_type": extension.replace(".", "").upper(),
        "file_size_bytes": file_size_bytes,
        "page_count": page_count,
        "file_hash": calculate_file_hash(file_path),
        "extracted_text": extracted_text,
        "character_count": len(extracted_text),
        "extracted_at": datetime.now(timezone.utc).isoformat(),
        "status": "processed",
    }
