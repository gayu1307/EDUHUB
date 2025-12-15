from flask import Blueprint, request, jsonify
from services.pdf_service import PDFService
from services.gemini_service import GeminiService
from services.firebase_service import FirebaseService
from utils.helpers import clean_ai_response, parse_ai_json, limit_text_length, api_response

ai_bp = Blueprint("ai", __name__)

@ai_bp.route("/generate-questions", methods=["POST"])
def generate_questions():
    file = request.files.get("file")
    count = request.form.get("count", 5)

    if not file:
        return jsonify(api_response(False, "PDF file is required")), 400

    try:
        count = int(count)
    except:
        count = 5

    text = PDFService.extract_text(file)
    text = limit_text_length(text, 3000)

    raw = GeminiService.generate_questions(text, count)
    cleaned = clean_ai_response(raw)
    data = parse_ai_json(cleaned)

    return jsonify(api_response(True, data)), 200