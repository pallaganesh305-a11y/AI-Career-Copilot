import os
from parser.pdf_parser import extract_text_from_pdf
from parser.docx_parser import extract_text_from_docx

def parse_resume(file_obj, filename: str, file_size_bytes: int) -> dict:
    """
    Parses an uploaded resume file and returns its text along with metadata details.
    
    Args:
        file_obj: Stream/file object to read.
        filename: Name of the uploaded file.
        file_size_bytes: Size of the uploaded file in bytes.
        
    Returns:
        dict: Containing text, filename, size, page count, character count, and word count.
        
    Raises:
        ValueError: For unsupported formats, empty files, or extraction failures.
    """
    if not filename:
        raise ValueError("File name must be provided.")
        
    if file_size_bytes <= 0:
        raise ValueError(f"The file '{filename}' is empty.")
        
    # File extension check
    ext = os.path.splitext(filename)[1].lower()
    
    if ext == ".pdf":
        extracted_text, page_count = extract_text_from_pdf(file_obj)
    elif ext in [".docx", ".doc"]:
        # NOTE: python-docx only supports DOCX. If .doc is passed, raise specific error
        if ext == ".doc":
            raise ValueError("Old Word formats (.doc) are not supported. Please convert to .docx.")
        extracted_text, page_count = extract_text_from_docx(file_obj)
    else:
        raise ValueError(f"Unsupported file type '{ext}'. Please upload a PDF or DOCX file.")
        
    # Compute counts
    char_count = len(extracted_text)
    word_count = len(extracted_text.split())
    
    # Format file size for presentation
    if file_size_bytes < 1024:
        size_str = f"{file_size_bytes} Bytes"
    elif file_size_bytes < 1024 * 1024:
        size_str = f"{file_size_bytes / 1024:.2f} KB"
    else:
        size_str = f"{file_size_bytes / (1024 * 1024):.2f} MB"
        
    return {
        "text": extracted_text,
        "filename": filename,
        "size_str": size_str,
        "page_count": page_count,
        "char_count": char_count,
        "word_count": word_count
    }
