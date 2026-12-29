
import pytest
from docx import Document

from src.trustlens.ingestion.document_parser import parse_document


def test_parse_txt_file(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text(
        "AI systems must follow human oversight requirements.",
        encoding="utf-8"
    )

    result = parse_document(file_path)

    assert result["file_type"] == "TXT"
    assert result["status"] == "processed"
    assert "human oversight" in result["extracted_text"]
    assert len(result["file_hash"]) == 64


def test_parse_docx_file(tmp_path):
    file_path = tmp_path / "sample.docx"

    document = Document()
    document.add_paragraph("AI governance requirements.")
    document.save(file_path)

    result = parse_document(file_path)

    assert result["file_type"] == "DOCX"
    assert "AI governance requirements" in result["extracted_text"]


def test_reject_unsupported_file(tmp_path):
    file_path = tmp_path / "sample.csv"
    file_path.write_text("name,value", encoding="utf-8")

    with pytest.raises(ValueError, match="Unsupported file type"):
        parse_document(file_path)


def test_reject_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="empty"):
        parse_document(file_path)


def test_reject_missing_file(tmp_path):
    file_path = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):
        parse_document(file_path)
