from docx import Document
import logging

logger = logging.getLogger(__name__)

def extract_text_from_docx(file_obj) -> tuple[str, int]:
    """
    Extracts plain text from a DOCX file using python-docx.
    
    Args:
        file_obj: A file-like object or file path.
        
    Returns:
        tuple[str, int]: Extracted text, and estimated number of pages.
        
    Raises:
        ValueError: If file is invalid or cannot be parsed.
    """
    text_blocks = []
    
    try:
        doc = Document(file_obj)
        
        # Extract paragraph text
        for paragraph in doc.paragraphs:
            if paragraph.text:
                text_blocks.append(paragraph.text)
                
        # Extract table text (often used in resumes)
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text:
                        text_blocks.append(cell.text)
                        
    except Exception as e:
        logger.error(f"Error reading DOCX file: {e}")
        raise ValueError(f"Failed to parse DOCX document: {str(e)}")
        
    extracted_text = "\n".join(text_blocks)
    if not extracted_text.strip():
        raise ValueError("Could not extract any readable text from the DOCX file.")
        
    # DOCX doesn't store direct page count. Let's estimate: ~500 words per page.
    word_count = len(extracted_text.split())
    estimated_pages = max(1, (word_count + 499) // 500)
    
    return extracted_text, estimated_pages
