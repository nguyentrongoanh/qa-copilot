import os
from ingest.parsers.pdf_parser import parse_pdf
from ingest.parsers.docx_parser import parse_docx
from ingest.parsers.md_parser import parse_md
from ingest.parsers.image_parser import parse_image
from ingest.parsers.pptx_parser import parse_pptx
from ingest.parsers.xlsx_parser import parse_xlsx


def load_file(path: str) -> str:
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        return parse_pdf(path)
    elif ext == ".docx":
        return parse_docx(path)
    elif ext == ".md":
        return parse_md(path)
    elif ext in [".png", ".jpg", ".jpeg"]:
        return parse_image(path)
    elif ext == ".pptx":
        return parse_pptx(path)
    elif ext == ".xlsx":
        return parse_xlsx(path)
    else:
        print(f"Unsupported file type: {ext}")
        return ""
