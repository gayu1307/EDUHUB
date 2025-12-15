import google.generativeai as genai
from config import GEMINI_API_KEY

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing. Check .env file")

genai.configure(api_key=GEMINI_API_KEY)

class GeminiService:
    @staticmethod
    def generate_questions(text, count=5):
        model = genai.GenerativeModel("gemini-1.5-flash")

        prompt = f"""
        Generate {count} multiple choice questions from the content below.

        Content:
        {text[:3000]}

        Return ONLY valid JSON:
        {{
          "questions": [
            {{
              "question": "",
              "options": ["A", "B", "C", "D"],
              "answer": "",
              "explanation": ""
            }}
          ]
        }}
        """

        response = model.generate_content(prompt)
        return response.text