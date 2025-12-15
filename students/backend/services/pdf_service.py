import PyPDF2
import io

class PDFService:
    @staticmethod
    def extract_text(file):
        """Extract text from PDF"""
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
        text = ""
        
        # Extract first 10 pages (to avoid token limits)
        max_pages = min(10, len(pdf_reader.pages))
        for page_num in range(max_pages):
            text += pdf_reader.pages[page_num].extract_text()
        
        # Limit to ~3000 words for Gemini
        words = text.split()[:3000]
        return ' '.join(words)