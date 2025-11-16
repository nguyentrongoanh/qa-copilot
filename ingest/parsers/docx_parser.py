from docx import Document

def parse_docx(file_path: str):
    document = Document(file_path)
    text = "\n".join([paragraph.text for paragraph in document.paragraphs])

    return text
