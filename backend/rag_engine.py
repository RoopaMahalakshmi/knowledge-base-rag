import google.generativeai as genai
import os
import logging
from typing import Dict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class RAGEngine:
    def __init__(self):
        self.setup_gemini()
        self.documents_text = ""  # Store all document text
        
    def setup_gemini(self):
        """Initialize Gemini API"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        
        # Use the latest Gemini model
        try:
            self.model = genai.GenerativeModel('gemini-2.0-flash')
            logger.info("Gemini API configured successfully")
        except Exception as e:
            logger.error(f"Model error: {str(e)}")
            raise

    def add_documents(self, file_paths: list):
        """Extract and store text from documents"""
        all_text = ""
        for file_path in file_paths:
            try:
                if file_path.lower().endswith('.txt'):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        all_text += f.read() + "\n\n"
                elif file_path.lower().endswith('.pdf'):
                    # Simple PDF extraction (you can enhance this if needed)
                    import PyPDF2
                    with open(file_path, 'rb') as f:
                        reader = PyPDF2.PdfReader(f)
                        for page in reader.pages:
                            all_text += page.extract_text() + "\n"
            except Exception as e:
                logger.error(f"Error reading {file_path}: {str(e)}")
                continue
        
        self.documents_text = all_text.strip()
        logger.info(f"Loaded {len(all_text)} characters from documents")

    def get_answer(self, query: str) -> Dict:
        """Get answer by sending documents + question directly to Gemini"""
        if not self.documents_text:
            return {
                "answer": "No documents have been uploaded yet. Please upload documents first.",
                "sources": [],
                "confidence": 0.0
            }

        prompt = f"""
        DOCUMENTS:
        {self.documents_text}

        QUESTION: {query}

        INSTRUCTIONS:
        - Answer the question based ONLY on the provided documents
        - Be concise and factual
        - If the information isn't in the documents, say so
        - Don't make up any information

        ANSWER:
        """
        
        try:
            response = self.model.generate_content(prompt)
            
            return {
                "answer": response.text,
                "sources": [{"file": "Uploaded documents", "excerpt": "Full document content used"}],
                "confidence": 1.0  # Since we're using the full context
            }
            
        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            return {
                "answer": f"Error: {str(e)}",
                "sources": [],
                "confidence": 0.0
            }