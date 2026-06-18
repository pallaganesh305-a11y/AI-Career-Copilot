import pdfplumber
import logging

logger = logging.getLogger(__name__)

def extract_text_from_pdf(file_obj) -> tuple[str, int]:
    """
    Extracts plain text from a PDF file using pdfplumber.
    
    Args:
        file_obj: A file-like object (e.g. BytesIO from streamlit uploader or file path)
        
    Returns:
        tuple[str, int]: Extracted text, and number of pages.
        
    Raises:
        ValueError: If file is invalid or cannot be parsed.
    """
    text = []
    num_pages = 0
    
    try:
        with pdfplumber.open(file_obj) as pdf:
            num_pages = len(pdf.pages)
            if num_pages == 0:
                raise ValueError("The PDF document contains no pages.")
                
            for page_num, page in enumerate(pdf.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)
                else:
                    logger.warning(f"Could not extract text from page {page_num}.")
                    
    except Exception as e:
        logger.error(f"Error reading PDF file: {e}")
        raise ValueError(f"Failed to parse PDF document: {str(e)}")
        
    extracted_text = "\n".join(text)
    if not extracted_text.strip():
        raise ValueError("Could not extract any readable text from the PDF file (it may be scanned/image-only).")
        
    return extracted_text, num_pages
